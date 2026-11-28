// main.ts — entry program for the news-image-20261127 bounty (v2).
// The repository holds the finished image (entry.png, 1024x1024,
// rendered by render.py from the FINAL LOCK v2.4 specification:
// 20 verified stories, 7 regions, "Editorial World Atlas" layout).
// This program only carries that image to the grader's output
// directory, byte for byte, so the graded bytes are exactly the
// image in the repository. Pure Node.js, standard library only.
// No network, no randomness, no timestamps in the output.
// Run with: node main.ts (Node >= 22).
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const scriptDir = dirname(fileURLToPath(import.meta.url));
const source = join(scriptDir, "entry.png");
const destDir = "/output";
const dest = join(destDir, "entry.png");

// The output directory may not exist yet (fresh grader container
// or a first local run), so create it. Recursive mkdir is a no-op
// when the directory already exists, and nothing is ever deleted.
mkdirSync(destDir, { recursive: true });
copyFileSync(source, dest);
const bytes = statSync(dest).size;
console.log("wrote " + dest + " " + bytes + " bytes");
