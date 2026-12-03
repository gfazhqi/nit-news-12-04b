// make.fun entry — "Sum up 4 December's world news in one image"
// The day's news image is committed beside this program; the program copies
// it byte-for-byte to /output/entry.png, so the two graded runs (run twice,
// same bytes) always match. Node 22, standard library only, no network.

import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Output dir: the grader sets MAKEFUN_OUTPUT_DIR; default to /output.
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const OUT = join(OUT_DIR, "entry.png");

// The source image sits next to this file at the repo root.
const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");

if (!existsSync(SRC)) {
  console.error(`missing source image: ${SRC}`);
  process.exit(1);
}

const bytes = readFileSync(SRC);
mkdirSync(dirname(OUT), { recursive: true });
writeFileSync(OUT, bytes);
console.log(`wrote ${OUT} (${bytes.length} bytes)`);
