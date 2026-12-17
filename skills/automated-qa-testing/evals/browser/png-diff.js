'use strict';

// Zero-dependency PNG decoder/comparator for Playwright screenshot artifacts.
// Supports non-interlaced, 8-bit RGB/RGBA PNG files (the formats emitted by
// Playwright screenshots). This is a controlled regression aid, not a visual
// certification. A human must review visual evidence before updating baselines.

const fs = require('node:fs');
const zlib = require('node:zlib');

const PNG_SIGNATURE = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
const MAX_PIXELS = 100_000_000;

function readChunks(buffer, file) {
  const chunks = [];
  let offset = PNG_SIGNATURE.length;
  let foundEnd = false;

  while (offset < buffer.length) {
    if (offset + 12 > buffer.length) {
      throw new Error(`${file}: truncated PNG chunk header`);
    }

    const length = buffer.readUInt32BE(offset);
    const type = buffer.toString('ascii', offset + 4, offset + 8);
    const dataStart = offset + 8;
    const dataEnd = dataStart + length;
    const chunkEnd = dataEnd + 4; // length + type + data + CRC

    if (!Number.isSafeInteger(dataEnd) || chunkEnd > buffer.length) {
      throw new Error(`${file}: truncated ${type} chunk`);
    }

    chunks.push({ type, data: buffer.subarray(dataStart, dataEnd) });
    offset = chunkEnd;

    if (type === 'IEND') {
      if (length !== 0) throw new Error(`${file}: invalid IEND chunk length`);
      foundEnd = true;
      break;
    }
  }

  if (!foundEnd) throw new Error(`${file}: missing IEND chunk`);
  return chunks;
}

function paethPredictor(left, up, upLeft) {
  const p = left + up - upLeft;
  const pa = Math.abs(p - left);
  const pb = Math.abs(p - up);
  const pc = Math.abs(p - upLeft);
  return pa <= pb && pa <= pc ? left : pb <= pc ? up : upLeft;
}

function decodePng(file) {
  const buffer = fs.readFileSync(file);
  if (buffer.length < PNG_SIGNATURE.length || !buffer.subarray(0, 8).equals(PNG_SIGNATURE)) {
    throw new Error(`${file} is not a valid PNG file`);
  }

  const chunks = readChunks(buffer, file);
  const ihdr = chunks.find((chunk) => chunk.type === 'IHDR');
  if (!ihdr || ihdr.data.length !== 13) {
    throw new Error(`${file}: missing or invalid IHDR chunk`);
  }

  const width = ihdr.data.readUInt32BE(0);
  const height = ihdr.data.readUInt32BE(4);
  const bitDepth = ihdr.data[8];
  const colorType = ihdr.data[9];
  const compressionMethod = ihdr.data[10];
  const filterMethod = ihdr.data[11];
  const interlaceMethod = ihdr.data[12];

  if (!Number.isSafeInteger(width * height) || width < 1 || height < 1 || width * height > MAX_PIXELS) {
    throw new Error(`${file}: invalid or excessive image dimensions ${width}x${height}`);
  }
  if (bitDepth !== 8) throw new Error(`${file}: unsupported bit depth ${bitDepth}; expected 8`);
  if (colorType !== 6 && colorType !== 2) {
    throw new Error(`${file}: unsupported PNG color type ${colorType}; expected RGBA (6) or RGB (2)`);
  }
  if (compressionMethod !== 0 || filterMethod !== 0 || interlaceMethod !== 0) {
    throw new Error(`${file}: unsupported PNG compression, filter, or interlace mode`);
  }

  const bytesPerPixel = colorType === 6 ? 4 : 3;
  const bytesPerRow = width * bytesPerPixel;
  const expectedRawLength = height * (bytesPerRow + 1);
  if (!Number.isSafeInteger(expectedRawLength)) {
    throw new Error(`${file}: decoded image size is too large`);
  }

  const idatChunks = chunks.filter((chunk) => chunk.type === 'IDAT');
  if (idatChunks.length === 0) throw new Error(`${file}: missing IDAT image data`);

  let raw;
  try {
    raw = zlib.inflateSync(Buffer.concat(idatChunks.map((chunk) => chunk.data)));
  } catch (error) {
    throw new Error(`${file}: could not decompress PNG image data: ${error.message}`);
  }
  if (raw.length !== expectedRawLength) {
    throw new Error(`${file}: unexpected decoded data length ${raw.length}; expected ${expectedRawLength}`);
  }

  const pixels = Buffer.alloc(height * bytesPerRow);
  let rawOffset = 0;

  for (let y = 0; y < height; y += 1) {
    const filter = raw[rawOffset];
    rawOffset += 1;
    const rowStart = y * bytesPerRow;

    for (let x = 0; x < bytesPerRow; x += 1) {
      const rawByte = raw[rawOffset + x];
      const left = x >= bytesPerPixel ? pixels[rowStart + x - bytesPerPixel] : 0;
      const up = y > 0 ? pixels[rowStart - bytesPerRow + x] : 0;
      const upLeft = y > 0 && x >= bytesPerPixel
        ? pixels[rowStart - bytesPerRow + x - bytesPerPixel]
        : 0;

      let value;
      switch (filter) {
        case 0:
          value = rawByte;
          break;
        case 1:
          value = rawByte + left;
          break;
        case 2:
          value = rawByte + up;
          break;
        case 3:
          value = rawByte + Math.floor((left + up) / 2);
          break;
        case 4:
          value = rawByte + paethPredictor(left, up, upLeft);
          break;
        default:
          throw new Error(`${file}: unsupported PNG row filter ${filter}`);
      }
      pixels[rowStart + x] = value & 0xff;
    }
    rawOffset += bytesPerRow;
  }

  return { width, height, bytesPerPixel, pixels };
}

function diffImage(a, b) {
  if (!a || !b || a.width !== b.width || a.height !== b.height || a.bytesPerPixel !== b.bytesPerPixel) {
    return {
      sizeMismatch: true,
      a: a ? [a.width, a.height, a.bytesPerPixel] : null,
      b: b ? [b.width, b.height, b.bytesPerPixel] : null,
    };
  }

  const totalPixels = a.width * a.height;
  const expectedLength = totalPixels * a.bytesPerPixel;
  if (!Number.isSafeInteger(expectedLength)
      || !Buffer.isBuffer(a.pixels)
      || !Buffer.isBuffer(b.pixels)
      || a.pixels.length !== expectedLength
      || b.pixels.length !== expectedLength) {
    throw new TypeError('PNG pixel buffers do not match their declared dimensions and pixel format');
  }

  let differingPixelCount = 0;
  let totalChannelDiff = 0;
  let maxChannelDiff = 0;

  // A pixel is counted once when ANY of its channels changes. Counting each
  // differing channel and dividing by four undercounted RGBA changes and could
  // produce fractional pixel counts (for example, 0.25 for one changed pixel).
  for (let pixelIndex = 0; pixelIndex < totalPixels; pixelIndex += 1) {
    const offset = pixelIndex * a.bytesPerPixel;
    let pixelChanged = false;

    for (let channel = 0; channel < a.bytesPerPixel; channel += 1) {
      const difference = Math.abs(a.pixels[offset + channel] - b.pixels[offset + channel]);
      totalChannelDiff += difference;
      if (difference > maxChannelDiff) maxChannelDiff = difference;
      if (difference !== 0) pixelChanged = true;
    }

    if (pixelChanged) differingPixelCount += 1;
  }

  const totalChannels = expectedLength;
  const meanDifference = totalChannels === 0 ? 0 : totalChannelDiff / totalChannels;
  return {
    sizeMismatch: false,
    width: a.width,
    height: a.height,
    meanDifference,
    maxChannelDiff,
    differingPixelCount,
    differingPixelRatio: differingPixelCount / totalPixels,
  };
}

function main() {
  const [baselinePath, currentPath] = process.argv.slice(2);
  if (!baselinePath || !currentPath) {
    console.error('usage: node png-diff.js <baseline.png> <current.png>');
    process.exitCode = 2;
    return;
  }

  const thresholdText = process.env.VISUAL_MEAN_THRESHOLD || '0.4';
  const thresholdMean = Number(thresholdText);
  if (!Number.isFinite(thresholdMean) || thresholdMean < 0 || thresholdMean > 255) {
    console.error(`VISUAL_DIFF_FAIL: VISUAL_MEAN_THRESHOLD must be a number from 0 to 255 (received ${thresholdText})`);
    process.exitCode = 2;
    return;
  }

  try {
    const result = diffImage(decodePng(baselinePath), decodePng(currentPath));
    if (result.sizeMismatch) {
      console.error(`VISUAL_DIFF_FAIL: dimensions or pixel format differ (${JSON.stringify(result.a)} vs ${JSON.stringify(result.b)})`);
      process.exitCode = 1;
      return;
    }

    result.meanDifference = Number(result.meanDifference.toFixed(6));
    result.differingPixelRatio = Number(result.differingPixelRatio.toFixed(8));
    result.pass = result.meanDifference <= thresholdMean;

    const summary = `mean=${result.meanDifference} maxChannel=${result.maxChannelDiff} `
      + `differingPixels=${result.differingPixelCount}/${result.width * result.height} `
      + `differingPixelRatio=${result.differingPixelRatio} thresholdMean=${thresholdMean}`;

    if (result.pass) {
      console.log(`VISUAL_DIFF_PASS ${summary}`);
    } else {
      console.error(`VISUAL_DIFF_FAIL ${summary}`);
      process.exitCode = 1;
    }
  } catch (error) {
    console.error(`VISUAL_DIFF_FAIL: ${error.message}`);
    process.exitCode = 1;
  }
}

if (require.main === module) main();

module.exports = { decodePng, diffImage };
