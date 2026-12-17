#!/usr/bin/env python3
"""Render every fenced Mermaid block in the Architecture Diagrams package.

Uses a locally installed Mermaid CLI (mmdc). It does not upload diagrams or
source files to a hosted renderer. Render output is temporary and deleted.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
FENCE = re.escape(chr(96) * 3)
FENCE_PATTERN = re.compile(
    r"^" + FENCE + r"mermaid[ \t]*\r?\n(.*?)^" + FENCE + r"[ \t]*$",
    flags=re.IGNORECASE | re.MULTILINE | re.DOTALL,
)


def collect_mermaid_blocks(root: Path = PACKAGE_ROOT) -> list[tuple[Path, int, str]]:
    """Return (markdown path, 1-based line, diagram source) for Mermaid fences."""
    blocks: list[tuple[Path, int, str]] = []
    for markdown_path in sorted(root.rglob("*.md")):
        # Evaluation fixtures and generated review reports are not canonical
        # Mermaid references. Ignored local reports must not change the
        # renderer's reference-diagram inventory.
        relative_parts = markdown_path.relative_to(root).parts
        if "fixtures" in relative_parts or "evals" in relative_parts:
            continue
        content = markdown_path.read_text(encoding="utf-8")
        for match in FENCE_PATTERN.finditer(content):
            source = match.group(1).strip()
            if not source:
                raise ValueError(f"Empty Mermaid block in {markdown_path}")
            line = content.count("\n", 0, match.start()) + 1
            blocks.append((markdown_path, line, source))
    return blocks


def render_blocks(mmdc: str, blocks: list[tuple[Path, int, str]], puppeteer_config: Path | None = None) -> tuple[str, list[str]]:
    executable = shutil.which(mmdc)
    if not executable:
        raise FileNotFoundError(f"Mermaid CLI executable not found: {mmdc}")

    version_result = subprocess.run(
        [executable, "--version"], check=False, capture_output=True, text=True, timeout=30
    )
    if version_result.returncode != 0:
        raise RuntimeError(
            "Could not determine Mermaid CLI version: "
            + (version_result.stderr.strip() or version_result.stdout.strip())
        )
    version = (version_result.stdout or version_result.stderr).strip()

    rendered: list[str] = []
    with tempfile.TemporaryDirectory(prefix="owct-mermaid-") as temp:
        temp_root = Path(temp)
        for index, (source_path, line, source) in enumerate(blocks, start=1):
            input_path = temp_root / f"diagram-{index:03d}.mmd"
            output_path = temp_root / f"diagram-{index:03d}.svg"
            input_path.write_text(source + "\n", encoding="utf-8")
            command = [executable, "-i", str(input_path), "-o", str(output_path)]
            if puppeteer_config is not None:
                command.extend(["-p", str(puppeteer_config.resolve())])
            result = subprocess.run(
                command,
                check=False, capture_output=True, text=True, timeout=90,
            )
            label = f"{source_path.relative_to(PACKAGE_ROOT)}:{line}"
            if result.returncode != 0 or not output_path.is_file() or output_path.stat().st_size == 0:
                details = (result.stderr or result.stdout).strip()
                raise RuntimeError(f"Mermaid render failed at {label}: {details}")
            rendered.append(label)
    return version, rendered


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Parse and render Mermaid code blocks in the Architecture Diagrams package."
    )
    parser.add_argument("--mmdc", default="mmdc", help="Mermaid CLI executable (default: mmdc)")
    parser.add_argument("--puppeteer-config", type=Path, help="optional Puppeteer JSON config passed to Mermaid CLI")
    args = parser.parse_args(argv)
    try:
        if args.puppeteer_config is not None and not args.puppeteer_config.is_file():
            raise FileNotFoundError(f"Puppeteer config does not exist: {args.puppeteer_config}")
        blocks = collect_mermaid_blocks()
        if not blocks:
            raise ValueError("No fenced Mermaid diagrams found in the Architecture Diagrams package")
        version, rendered = render_blocks(args.mmdc, blocks, args.puppeteer_config)
    except (OSError, UnicodeError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    print(f"Mermaid CLI: {version}")
    print(f"Rendered diagrams: {len(rendered)}")
    for label in rendered:
        print(f"PASS {label}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
