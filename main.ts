// News-image entry (Node 22, standard library only): the entry is the
// entry.png beside this file, drawn by draw_news.py from the news reported
// on Saturday 5 December 2026, and this program copies it to the output
// directory. Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const dst = join(outDir, 'entry.png');

copyFileSync(src, dst);

// Local feedback only: the gate refuses a picture past 1 MiB or
// 1024x1024, so say so on stderr instead of failing silently.
const bytes = statSync(dst).size;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes (max 1048576)`);
}
