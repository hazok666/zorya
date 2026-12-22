# ZORYA: handover

ZORYA: Last Guardian is a retro 16-bit side-scrolling space shooter for phones in landscape. Eric Falk is the art director and player, not a coder. Claude builds. Eric generates art from prompt cards, playtests and directs.

**Read this section first. Saved 2026-12-22 at 16:30. Game version v026.**

## Where things stand
- **Live:** https://hazok666.github.io/zorya/ (GitHub `hazok666/zorya`, public, branch `main`, root `index.html`). All work is committed and pushed.
- **Sector 1, Sunset Sea:** complete. **Sector 2, Ember Rift:** complete (eye enemies, growing lasers, cloud dive, boss "THE GAZE", placeholder name, own music).
- **v023:** health bar. Three hits per ship; hitting and killing refills it (HEAL_* constants in `tools/build/mk_v023.py`).
- **v024-v026:** new animated intro, four painted scenes, approved script (see the story lore doc).
- **Hidden level menu:** tap the logo 5 times fast. Web only: set `DEV=false` for an iOS build.
- **Last check (v026):** the bot clears both sectors, checkpoints restart correctly, no page errors. The bot lost no lives, so it says nothing about difficulty.

## Not yet tested or decided
- Eric has not reported a playtest of the health bar, and Claude has not tested anything on a real phone.
- Scene 4 ship came out red-orange, not white and gold. Claude suggested a new card "8b"; Eric has not answered.
- Scene 3 creature (card 6) came back as three broken pieces; the game uses one head with the game's eyes. Eric has not commented.
- Level count: Claude suggested 3 green cloud sea, 4 ice storm, 5 final boss. Eric has not answered. Keeping four levels is the alternative.

## Ideas Eric has given for later (details in the story lore doc)
- Final boss: gigantic, three parts, never fully seen; maybe something blotting out a blood moon.
- Ice level with a see-through hail/ice storm texture in front, for atmosphere only.
- Cloud sea with a low moon, remade in greens (his screenshot is inspiration only).

## Next step
Ask Eric how the first two sectors and the intro felt on his phone. Then start Sector 3.

## How to build the next version
- Copy the latest `tools/build/mk_v0NN.py`. It patches `src/src_v026.html` (source, with `__ART__`, `__ZORYA__`, `__GUARD__`), takes ART from the current `index.html` and writes `index.html`.
- Intro code: `tools/build/intro_moon.js` (scene 1), `intro_scenes.js` (scenes 2-4). `mk_v026.py` inserts both; to change them, patch the block in the latest `src_`.
- Art cutting: `tools/art/r5_ember.py` (Ember), `r4_intro.py` and `r4_scenes.py` (intro, green key). Sources are in `art/`.
- Checks: `node --check` on the longest script, `python3 tools/test/run_v021.py <shot_dir> [runs]`, `tools/test/record_intro.py` for the intro video frames. Test hook: `window.__zor`.

## Artifacts (all private)
- "ZORYA sector 1 prototype" (the game): 331abd4b-596c-43b5-b894-1ca84100e457
- "ZORYA art round 4" (intro cards): 7be348a1-8a09-4e9d-9bc3-3a114b7ebdc8
- "ZORYA art round 3": 32018c41-d649-4bdd-8baf-c2852de9ef6c
- "ZORYA Ember Rift sky" (preview): a5a52b3b-169c-40f0-a0b0-6f8821181c21

## Working rules from Eric
- Art pages keep the round 3 layout exactly. Never edit an existing prompt card; add a new one.
- When he asks for "a little" change, change a little.
- Lasers always start in the middle of the iris and grow out as a warning, never dotted lines.
- Never attach moodboard, stock or screenshot references to generations. No IP look-alikes (no Beholder, no Eye of Cthulhu, no R2-D2 or X-wing, no Cthulhu or Necronomicon names).
- His moodboard folder on his computer is read-only.

---

# Older notes (history; the section above wins where they differ)


ZORYA is a retro 16-bit side-scrolling space shooter for phones in landscape. Eric Falk is the art director and player, not a coder. Claude builds.

- **Live:** https://hazok666.github.io/zorya/ (GitHub Pages, branch `main`, root `index.html`).
- **Decisions and history:** the Claude Project "Game Design From scratch". Read `ZORYA_story_lore.md`, `ZORYA_worlds.md`, `ZORYA_art_round3.md` and the latest `ZORYA_v0xx_notes.md` first.

## v019 (2026-12-22): type hierarchy
- Eric: keep Silkscreen (pixel look) for small levels; big headings in white bold Silkscreen; each sector name as art-directed 3D pixel lettering in the sector's colours.
- `title3d(n)` + `SECTORS` in the game draws the name (Russo One face, extruded). Fonts are embedded (`art/fonts/`, with licences).
- Build `tools/build/mk_v019.py`, test `tools/test/run_v019.py`.

## v018 (2026-12-22): boss fight reworked after Eric's playtest
- Eric: level length good; boss too hard with single shot, too long, pattern predictable.
- Boss: hover (stalks ship), then random ram (wind-up, dash to x=136), brood burst, or spit stream. No repeat twice. Chest never opens while ramming. Core HP 160.
- Weapon capsules during the fight (every 7 s, plus one per broken limb). Weapon level never below 2 against the boss.
- Build `tools/build/mk_v018.py`, test `tools/test/run_v018.py`.

## v017 (2026-12-22): new Halcyon, no robot, painted asteroids
- ATRA is the ship's computer: voice only, no body (Eric's decision). Full charge now fires a heavy blast from the gun (pierces enemies, clears bullets in its path).
- Shots and laser leave the visible gun (ship.x+38, ship.y+7). Flames and blast are pixel sprites.
- Asteroids from two sheets: `tools/art/r4_ship_rocks.py` -> `art/r4/rock00-25.png`, two depth layers.
- Enemy and boss fire thinned because the robot used to soak up bullets. Build `tools/build/mk_v017.py`, test `tools/test/run_v017.py`.

## v016 (2026-12-22): new boss from Eric's art
- Sprites: `tools/art/boss_r4.py` -> `art/r4/` (body closed/open with baked wings cut off, two wing poses, limb). Build: `tools/build/mk_v016.py`; test: `tools/test/run_v016.py`.
- Body and wings: 1 art px = 1 world unit, smoothed with scale2x. Limbs: 1 art px = 1 screen px.
- Fight: core 220 HP, limbs 55, each chest opening soaks max 22. Bot: 31-87 s depending on weapon (never played by a human yet).

## Repo layout

| Path | What |
|---|---|
| `index.html` | The built game: one file, all art (base64 PNG) and the logo embedded. This is what Pages serves. |
| `src/src_v015.html` | Source of the current version. Has the placeholders `__ART__`, `__ZORYA__`, `__GUARD__`. |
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

## v015
- Effects are hi-res sprites generated in code (orbs, bolts, hit stars, round capsules); the square glow layer is gone. Homing shots and pickup are violet (lime belongs to the enemy).
- Ground gap fixed: the shore is 48 px taller.

## v014
- Straight layered exhaust flame drawn in code; teal/magenta dithered nebula; sparkle stars. Direction: SNES/Mega Drive colours at 720p.
- Waiting for art: "Asteroid sheet v1" (green background, lit from above so rocks can be flipped) and "Halcyon v4" (no flame), plus "Wretch v2".

## Where things stand (v013)
- **720p:** the buffer is 1280×720 (`RS=2`). World coordinates are still 640×360; hi-res images (`hr` flag, keys `h[wsmk]N`) draw at half size, so 1 art pixel = 1 screen pixel. This replaces the one-pixel-size rule above.
- **Sky:** morphing WebGL nebula, hi-res stars, darkened upper sky, smaller planet, wreck, asteroid belt, floating rocks, foreground dust.
- **Brood:** about 25 % bigger, built by `mk_v013.py` from the full-size rebuilds in `art/r3`.
- Level, checkpoints and sector card as in v012. Test: `tools/test/run_v013.py`.
- **Next:** 1. Eric generates "Wretch v2 (720p)"; judge it on the phone, then redraw the brood, ship, shore and boss at 720p (skip the Boss v1 cards). 2. Tune difficulty from playtest. 3. Sectors 2-4, endless mode.

## v021 (2026-12-22): Sector 2, Ember Rift
- Code: `tools/build/sector2.js`, injected by `tools/build/mk_v021.py`; sky from `tools/art/ember_sky.js`; iris points `art/r5/iris.json`.
- Plays after sector 1 (ship, weapon, score carry over). "SECTOR 2 >" on the title starts it directly.
- Enemies: Watcher, Stalker (armoured while shut), Cluster (splits into small eyes), lasers only (1.3 s growing warning, 0.7 s fire, from the iris).
- Part B after checkpoint 1: dive into the clouds, red lightning. Boss "THE GAZE" (name is a placeholder): six eyes, 24 HP each, hittable only while open.
- Background pixel size 3 (rendered 427x240).
- Test: `tools/test/run_v021.py <shot_dir>`. Not tested on a real phone.

## v022 (2026-12-22)
- Story intro (four panels, tap to advance, SKIP) after TAP TO START. `tools/build/intro_dev.js`.
- Hidden level menu: five quick taps on the title logo. `const DEV=true` in intro_dev.js; set false for an iOS build. Dev runs skip the high-score table. "SECTOR 2 >" title button removed.
- Sector 2 has its own stage track (`SONGS.stage2`); boss music is still shared.

## v023 (2026-12-22)
- Health bar: each ship takes 3 hits (HIT_COST 34). Damage dealt and kills refill it (HEAL_* constants in tools/build/mk_v023.py).

## v024 (2026-12-22)
- Intro panel 1: red moon with a tentacled limb coiling round it (tools/build/intro_moon.js, drawn in code). The sleeper is never shown.

## v025 (2026-12-22)
- Animated intro panel 1 from Eric's art (art/intro, tools/art/r4_intro.py, tools/build/intro_moon.js): limbs bent along spines, drifting clouds, slow push.
- Same day: removed the second limb (Eric: one limb is more mysterious).

## v026 (2026-12-22)
- Intro panels 2-4 rebuilt in the painted look (tools/build/intro_scenes.js, tools/art/r4_scenes.py). Panel 3 uses one head from the card 6 art with the game eyes.
