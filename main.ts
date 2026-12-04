import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const OUT = join(OUT_DIR, "entry.png");
const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
if (!existsSync(SRC)) { console.error("missing " + SRC); process.exit(1); }
const bytes = readFileSync(SRC);
mkdirSync(dirname(OUT), { recursive: true });
writeFileSync(OUT, bytes);
console.log("wrote " + OUT);
