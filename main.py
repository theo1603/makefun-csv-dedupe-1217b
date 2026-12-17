"""Fastest CSV Dedupe Sprint in Node entry.

Writes a short Node program (main.mjs) to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``). The program
reads each ``/input/<id>.in`` CSV and writes ``/output/<id>.out``:
header once unchanged, exact duplicate data rows removed keeping
the first occurrence in original order, rows compared as whole
lines (so quoted fields need no parsing), a single trailing empty
line ignored, every output line ending in a newline.

Python 3 standard library only; deterministic.
"""

import os

ENTRY = """// main.mjs - fast CSV dedupe: one pass, one Set lookup per row.
// Whole-file read/split/join; whole-line compare keeps quotes intact.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';

mkdirSync('/output', { recursive: true });
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync(`/input/${name}`, 'utf8').split('\\n');
  if (lines.at(-1) === '') lines.pop(); // single trailing empty line
  const seen = new Set(lines.slice(0, 1)); // header: printed once
  const out = lines.slice(0, 1);
  for (let i = 1; i < lines.length; i++) {
    const before = seen.size;
    seen.add(lines[i]); // exact match; first occurrence wins
    if (seen.size > before) out.push(lines[i]);
  }
  const text = out.length ? out.join('\\n') + '\\n' : '';
  writeFileSync(`/output/${name.slice(0, -3)}.out`, text);
}
"""


def main() -> None:
    # Gate: UTF-8 text of 1-1000 characters, not only white space.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("entry fails the gate: %d chars" % len(ENTRY))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
