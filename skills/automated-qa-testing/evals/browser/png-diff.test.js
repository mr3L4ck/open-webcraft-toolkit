'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const zlib = require('node:zlib');
const test = require('node:test');
const { decodePng, diffImage } = require('./png-diff');

function image(width, height, bytesPerPixel, pixels) {
  return { width, height, bytesPerPixel, pixels: Buffer.from(pixels) };
}

function pngChunk(type, data) {
  const length = Buffer.alloc(4);
  length.writeUInt32BE(data.length, 0);
  const name = Buffer.from(type, 'ascii');
  const crcPlaceholder = Buffer.alloc(4); // decoder intentionally validates structure, not CRC
  return Buffer.concat([length, name, data, crcPlaceholder]);
}

function makeRgbaPng(width, height, pixelBytes, interlaceMethod = 0) {
  const signature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(width, 0);
  ihdr.writeUInt32BE(height, 4);
  ihdr[8] = 8; // bit depth
  ihdr[9] = 6; // RGBA
  ihdr[10] = 0;
  ihdr[11] = 0;
  ihdr[12] = interlaceMethod;

  const rowLength = width * 4;
  const scanlines = Buffer.alloc(height * (rowLength + 1));
  for (let y = 0; y < height; y += 1) {
    scanlines[y * (rowLength + 1)] = 0; // PNG filter None
    pixelBytes.copy(scanlines, y * (rowLength + 1) + 1, y * rowLength, (y + 1) * rowLength);
  }

  return Buffer.concat([
    signature,
    pngChunk('IHDR', ihdr),
    pngChunk('IDAT', zlib.deflateSync(scanlines)),
    pngChunk('IEND', Buffer.alloc(0)),
  ]);
}

test('one changed RGBA channel counts exactly one whole pixel', () => {
  const before = image(2, 2, 4, Buffer.alloc(16));
  const afterPixels = Buffer.alloc(16);
  afterPixels[1] = 25; // one channel in pixel 0
  const result = diffImage(before, image(2, 2, 4, afterPixels));

  assert.equal(result.sizeMismatch, false);
  assert.equal(result.differingPixelCount, 1);
  assert.equal(result.differingPixelRatio, 0.25);
  assert.equal(result.meanDifference, 25 / 16);
});

test('multiple changed channels in one pixel still count as one pixel', () => {
  const before = image(2, 1, 4, Buffer.alloc(8));
  const afterPixels = Buffer.alloc(8);
  afterPixels[0] = 10;
  afterPixels[1] = 20;
  afterPixels[3] = 30;
  const result = diffImage(before, image(2, 1, 4, afterPixels));

  assert.equal(result.differingPixelCount, 1);
  assert.equal(result.differingPixelRatio, 0.5);
});

test('changes in separate pixels count separately', () => {
  const before = image(3, 1, 4, Buffer.alloc(12));
  const afterPixels = Buffer.alloc(12);
  afterPixels[0] = 1;
  afterPixels[8] = 1;
  const result = diffImage(before, image(3, 1, 4, afterPixels));

  assert.equal(result.differingPixelCount, 2);
  assert.equal(result.differingPixelRatio, 2 / 3);
});

test('identical images report zero changed pixels and zero mean difference', () => {
  const pixels = Buffer.from([1, 2, 3, 255, 8, 9, 10, 255]);
  const result = diffImage(image(2, 1, 4, pixels), image(2, 1, 4, pixels));

  assert.equal(result.differingPixelCount, 0);
  assert.equal(result.differingPixelRatio, 0);
  assert.equal(result.meanDifference, 0);
  assert.equal(result.maxChannelDiff, 0);
});

test('RGB images count a changed pixel once', () => {
  const before = image(2, 1, 3, Buffer.alloc(6));
  const afterPixels = Buffer.alloc(6);
  afterPixels[2] = 99;
  const result = diffImage(before, image(2, 1, 3, afterPixels));

  assert.equal(result.differingPixelCount, 1);
  assert.equal(result.differingPixelRatio, 0.5);
});

test('dimension or pixel-format mismatch is reported without comparing buffers', () => {
  assert.equal(diffImage(image(1, 1, 4, Buffer.alloc(4)), image(2, 1, 4, Buffer.alloc(8))).sizeMismatch, true);
  assert.equal(diffImage(image(1, 1, 4, Buffer.alloc(4)), image(1, 1, 3, Buffer.alloc(3))).sizeMismatch, true);
});

test('invalid pixel buffer lengths throw a clear error', () => {
  assert.throws(
    () => diffImage(image(2, 1, 4, Buffer.alloc(4)), image(2, 1, 4, Buffer.alloc(8))),
    /pixel buffers do not match/,
  );
});

test('PNG decoder reads a valid 8-bit RGBA screenshot', (t) => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'owct-png-diff-'));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  const file = path.join(dir, 'fixture.png');
  const sourcePixels = Buffer.from([10, 20, 30, 255, 40, 50, 60, 255]);
  fs.writeFileSync(file, makeRgbaPng(2, 1, sourcePixels));

  const decoded = decodePng(file);
  assert.equal(decoded.width, 2);
  assert.equal(decoded.height, 1);
  assert.equal(decoded.bytesPerPixel, 4);
  assert.deepEqual(decoded.pixels, sourcePixels);
});

test('PNG decoder rejects truncated data and unsupported interlacing', (t) => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'owct-png-diff-invalid-'));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  const file = path.join(dir, 'truncated.png');
  fs.writeFileSync(file, Buffer.from([137, 80, 78, 71, 13, 10, 26, 10, 0, 0]));
  assert.throws(() => decodePng(file), /truncated PNG chunk header/);

  const interlaced = path.join(dir, 'interlaced.png');
  const pixels = Buffer.from([1, 2, 3, 255]);
  fs.writeFileSync(interlaced, makeRgbaPng(1, 1, pixels, 1));
  assert.throws(() => decodePng(interlaced), /unsupported PNG compression, filter, or interlace mode/);
});
