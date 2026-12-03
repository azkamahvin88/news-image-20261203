// Thursday 3 December 2026 — The World on One Page.
//
// This entry's image is drawn by draw.py (PIL + DejaVu, run by the
// builder in this session) and committed as entry.png beside this
// file. The program below only carries that image to the grader's
// output directory, so the run is byte-identical every time: no
// clock, no network, no randomness.
//
// Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SOURCE = join(HERE, "entry.png");
const TARGET = join(OUT_DIR, "entry.png");

// The gate's limits for a news-image entry: a whole PNG or JPEG of
// at most 1 MiB and 1024 by 1024 pixels. Check the file we ship and
// say so on stderr when it is past any of them; the copy still runs.
function gateNotes(bytes: Buffer): string[] {
  const notes: string[] = [];
  if (bytes.length > 1048576) {
    notes.push(`entry.png is ${bytes.length} bytes (max 1048576)`);
  }
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = pngMagic.every((b, i) => bytes[i] === b);
  const isJpeg = bytes[0] === 0xff && bytes[1] === 0xd8 && bytes[2] === 0xff;
  if (!isPng && !isJpeg) {
    notes.push("entry.png is neither a PNG nor a JPEG");
    return notes;
  }
  if (isPng && bytes.length >= 24) {
    const w = bytes.readUInt32BE(16);
    const h = bytes.readUInt32BE(20);
    if (w > 1024 || h > 1024) notes.push(`entry.png is ${w}x${h} (max 1024x1024)`);
  }
  return notes;
}

const image = readFileSync(SOURCE);
for (const note of gateNotes(image)) console.error(`gate: ${note}`);
mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(TARGET, image);
// Verify the copy landed whole: the grader runs this program twice
// and both runs must write the same bytes, so a short write here
// would fail loudly instead of silently shipping a torn image.
const written = readFileSync(TARGET);
if (!written.equals(image)) throw new Error("copy mismatch: entry.png did not land whole");
console.log(`wrote ${TARGET} (${image.length} bytes)`);
