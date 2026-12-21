# ZORYA: handover

ZORYA is a retro 16-bit side-scrolling space shooter for phones in landscape. Eric Falk is the art director and player, not a coder. Claude builds.

- **Live:** https://hazok666.github.io/zorya/ (GitHub Pages, branch `main`, root `index.html`).
- **Decisions and history:** the Claude Project "Game Design From scratch". Read `ZORYA_story_lore.md`, `ZORYA_worlds.md`, `ZORYA_art_round3.md` and the latest `ZORYA_v0xx_notes.md` first.

## Repo layout

| Path | What |
|---|---|
| `index.html` | The built game: one file, all art (base64 PNG) and the logo embedded. This is what Pages serves. |
| `src/src_v012.html` | Source of the current version. Has the placeholders `__ART__`, `__ZORYA__`, `__GUARD__`. |
| `src/logo_z.txt`, `src/logo_g.txt` | Base64 of Eric's logo (ZORYA / Last Guardian). |
| `art/r1`, `art/r2`, `art/r3` | Processed sprites from art rounds 1–3, at game pixel size (1 art pixel = 1 game pixel). |
| `tools/build/mk_v0xx.py` | Patch scripts: each one reads the previous `src_`, applies exact-string replacements (asserted), writes the new `src_` and builds `zorya_v0xx.html`. |
| `tools/art/grid.py` | `rebuild()` recovers the true pixel grid of an AI sheet (about 5.73 image px per art px on 1376×768), takes the median colour per cell and keys out the grey `#A0A0A0` background. |
| `tools/art/brood_pop.py` | Readability pass for the brood: lighter flesh, more contrast, a dark 1 px halo. |
| `tools/art/mock_sector1.py` | Composes a static 640×360 mock from the parts, to judge art before building. |
| `tools/build/art_round3_page.html` + `mk_r3.py` | The prompt checklist page (artifact "ZORYA art round 3"). |
| `tools/test/*.py` | Playwright checks: a full bot run, screenshots, boss kill time. |
| `tools/voice/` | meSpeak voice chain. Unused since v009: the companion no longer talks. |

The scripts still hold absolute paths from the original cloud workspace (`/home/claude/...`). Adjust them to the repo paths before running.

## How to build a new version
1. Copy the latest patch script to `mk_v0NN.py`. Read from the latest `src_`, write a new `src_`. **Always patch the `src_` file, never only the build** (an early bug lost fixes this way).
2. Use exact-string `rep()` with a count assert, so a patch that misses fails loudly.
3. Build: replace `__ART__` with the JSON map of name → data URL, and `__ZORYA__` / `__GUARD__` with the logo text. The simplest ART source is the `const ART={...}` already inside the current `index.html`; add or override keys with new PNGs from `art/`.
4. Check: extract the `<script>` blocks and run `node --check`, then the bot run (no page errors, sector clears) and screenshots.
5. Copy the build to `index.html`, commit, push. Update the artifact "ZORYA sector 1 prototype", if available, and write `ZORYA_v0NN_notes.md` to the project.

**Test hook:** `window.__zor` (S, M, step, render, newRun, go, tap, press, setStick, bossNow, preview, playMusic, jingle).

## Fixed rules
- **Resolution:** 640×360 game buffer, blitted 2× to a 1280×720 canvas.
  - The intro and title use a 960×540 layout under a 4/3 transform.
  - The HUD and UI screens keep a 480×270 layout, drawn scaled 4/3 via `UI()`.
- **One pixel size for all art.** Background parts are generated as separate sprites at the sprites' pixel size and composed in code. A bigger thing gets more pixels, never bigger pixels.
- **Readability first:**
  - bullets and enemies are the brightest, sharpest things on screen;
  - background motion stays dim, slow or far, never toward the player;
  - foreground silhouettes stay low on the screen.
- **Colour per world:** each world has a dominant colour and one accent. Enemy bullets take a colour the world doesn't use, always with a white core and a dark edge. In sector 1 they're acid lime, so no lime in that world's scenery. The player's shots are white-cyan.
- **The brood:** grotesque alien aberrations, arcade body horror. Each type must have a distinct silhouette. Lime eyes, drool and splatter.
  - Splatter must never read as a bullet: it falls in gravity arcs, uses olive tones and has no white core.
- **IP:**
  - No Beholder look (a ball with one central eye and eyestalks).
  - No Eye of Cthulhu look (a veined eyeball, or a toothed mouth splitting the eye).
  - No R2-D2, no X-wing, no real Alien ship names.
  - Lovecraft themes only, our own names: no Cthulhu, no Necronomicon.
  - Never attach moodboard or stock images to generations.
- **Prompt cards:** never edit an existing card. A change is a new card ("X v2") below it.
- **The companion ATRA** is the drone weapon only. No dialogue, no voice.

## Art pipeline
1. Eric generates from the prompt page. Each card says what to attach: the Halcyon v3 as style anchor, then his own finished images.
2. `grid.rebuild()` on the sheet. Split the frames by transparent columns (merge the smallest gaps down to the known frame count).
3. Size check against the Halcyon (54×30).
   - Shrink when needed: BOX downscale, median-cut palette, alpha threshold, dark outline.
   - Hand-pixel tiny things that turn to mush.
4. Readability: test against the real background in a mock before building.
5. Pad animation frames to a stable size (bottom-aligned for winged creatures).

## Where things stand (v012)
- **Sector 1, the Sunset Sea:** art as in v011. Sector card with the log line. Part A (90 s), checkpoint, part B (90 s), checkpoint, warning, boss.
- The Brood Sac births 4 Wretches when killed (0.3 s grace before they can hit or be hit).
- A bot clears it in about 3.3-3.5 min; a person will be slower on the boss. Not yet playtested by Eric.
- `tools/build/mk_v012.py` and `tools/test/run_v012.py` use repo-relative paths. Older scripts still hold `/home/claude/...` paths.
- **Next:**
  1. the sector 1 boss: cosmic horror redesign of the Husk (art card "Boss v1" on the round 3 page), a longer fight (60-90 s);
  2. tune difficulty from Eric's playtest;
  3. sectors 2-4 (Ember Rift, Glacier Moon, The Rift) for 1.0;
  4. endless mode; arcade vs story modes.
