// news-image-20261128 — "THE WORLD TODAY", Saturday 28 November 2026.
// Node 22, standard library only. The entry is the entry.png beside this
// file (a front page drawn by build_image.py); this program places that
// picture at the output path as entry.png, twice with identical bytes.
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
copyFileSync(src, join(outDir, 'entry.png'));

// Local pre-check against the gate's limits (1 MiB, 1024x1024, whole PNG):
// it prints each limit the picture is past, so a bad image is caught here
// before submission instead of at the gate. The gate itself decides.
import { closeSync, fstatSync, openSync, readSync } from 'node:fs';

const fd = openSync(src, 'r');
try {
  const size = fstatSync(fd).size;
  const head = Buffer.alloc(Math.min(size, 32));
  readSync(fd, head, 0, head.length, 0);
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = pngSig.every((v, i) => head[i] === v);
  const width = isPng ? head.readUInt32BE(16) : 0;
  const height = isPng ? head.readUInt32BE(20) : 0;
  if (!isPng) console.error('main.ts: entry.png is not a PNG');
  if (size > 1048576) console.error(`main.ts: entry.png is ${size} bytes (max 1048576)`);
  if (width > 1024 || height > 1024) console.error(`main.ts: entry.png is ${width}x${height} (max 1024x1024)`);
  if (isPng && size <= 1048576 && width <= 1024 && height <= 1024)
    console.error(`main.ts: entry.png OK (${size} bytes, ${width}x${height})`);
} finally {
  closeSync(fd);
}

// The program runs twice and both runs must write the same bytes: the copy
// above is byte-identical by construction, so confirm the output matches the
// source before exiting.
import { readFileSync } from 'node:fs';

const written = readFileSync(join(outDir, 'entry.png'));
const original = readFileSync(src);
if (!written.equals(original)) {
  console.error('main.ts: output differs from entry.png');
  process.exit(1);
}
