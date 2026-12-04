// main.ts — copy entry.png into the grader output directory and print the byte count.
//
// Output directory resolution: MAKEFUN_OUTPUT_DIR when set, else /output.
// Fails with a clear error if the source entry.png is missing.
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const OUT = join(OUT_DIR, "entry.png");

if (!existsSync(SRC)) {
  console.error(`main.ts: source image not found at ${SRC}`);
  process.exit(1);
}

const bytes = readFileSync(SRC);
mkdirSync(dirname(OUT), { recursive: true });
writeFileSync(OUT, bytes);
console.log(`copied ${bytes.length} bytes -> ${OUT}`);
