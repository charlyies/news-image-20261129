// main.ts — renders the front page by running compose.py, then places the
// result at $MAKEFUN_OUTPUT_DIR/entry.png (default: /output/entry.png).
// The renderer is fully deterministic: same input, same bytes, every run.
import { execFileSync } from "node:child_process";
import { mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const target = join(outDir, "entry.png");
execFileSync("python3", [join(root, "compose.py"), target], {
  stdio: "inherit",
});
console.log(`wrote ${target}`);
