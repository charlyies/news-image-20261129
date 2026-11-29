// Entry point for the news-image-20261129 submission (Node 22, stdlib only).
// The graded image is the entry.png rendered beside this file; the program
// copies it to the grader's output directory. Outside the grader,
// MAKEFUN_OUTPUT_DIR stands in for /output, e.g.:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The copy is byte-identical to entry.png.

import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
