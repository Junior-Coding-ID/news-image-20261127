// news-image-20261127 entry (Node 22, standard library only).
// The entry image is the entry.png beside this file, drawn by render.py
// in this same session from the FINAL LOCK v2 layout; this program
// copies it to the grader's output directory as /output/entry.png.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
const src = join(here, 'entry.png');
if (!existsSync(src)) {
  throw new Error(`entry.png missing next to main.ts (${src})`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));
