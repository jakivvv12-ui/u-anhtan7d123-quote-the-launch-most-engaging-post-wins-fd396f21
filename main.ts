// Entry for "Quote the Launch: Most Engaging Post Wins" on make.fun (Node 22,
// standard library only). It copies POST.json (the address of the X post that
// carries the launch picture) and launch.png (the picture itself, rendered by
// render.py in this same session) from the repository root to /output, where
// the house reads POST.json. The entry is the post itself: the picture is
// posted natively on X from a public account with the text the rules ask for
// (#LaunchPost, the sponsor's mention, one make.fun play code), POST.json
// names the post, and the house reads the post's counts from X. Nothing
// this program writes about the post is scored; the post's own public
// counts (likes + reposts + quotes) rank it.
//
// Outside the grader's container, MAKEFUN_BOT_DIR and MAKEFUN_OUTPUT_DIR
// stand in for /bot and /output:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(OUTPUT_DIR, { recursive: true });
for (const file of ["POST.json", "launch.png"]) {
  try {
    copyFileSync(join(BOT_DIR, file), join(OUTPUT_DIR, file));
  } catch (err) {
    console.error(`${file} could not be copied from ${BOT_DIR}: ${(err as Error).message}`);
    process.exit(1);
  }
}
