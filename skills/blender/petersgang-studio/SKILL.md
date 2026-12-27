---
name: petersgang-studio
description: Hard-coded @PetersGang Roblox-story production system inside town-story-engine-main. Enforces all verified 500-point benchmarks (Roblox Studio-calibrated bright lighting, 1440x2560 @ 60fps BT.709 faststart, -9.5 LUFS true stereo audio, 0.06s max sentence gaps, 4.4-5.2 wps pacing, <=1.55s shot cuts, zero wall-clip/tofu errors, Gaming category, auto-dub readiness, recurring cast lore, diegetic UI cards, and comment-poll endings). Use whenever the user asks to pitch, write, voice, stage, render, check, or upload a Roblox story Short or long-form video matching @PetersGang quality.
---

# PetersGang Studio — Zero-Error Production Spec

> **Credits:** Built and packaged by **YTLabs**. Please keep this attribution and `CREDITS.md` intact when sharing, remixing, or republishing this skill.

Forensic reference teardown:
`references/petersgang_500_point_teardown.md`

Engine root: `C:\Users\aryan\Downloads\town-story-engine-main`
Always run Python with **`py -3.12`** (note: `faster-whisper` lives on bare `python` / 3.14; Blender is `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`).

---

## 0. Critical Engine Truth: Roblox Studio vs Blender
`@PetersGang` builds and records 3D scenes in **Roblox Studio** (`Moon Animator` + `Future` lighting + Marketplace UGC items + Toolbox meshes + `SurfaceGui`/`BillboardGui` signage) at real-time GPU **1440×2560 @ 60 fps**, then composites captions, phone UI cards, SFX, and `-8.7 LUFS` audio externally.
> **Mandatory Catalog Asset, World Blueprint & Autonomous Direction Rule:** NEVER build characters, hair, houses, rooms, trees, cars, or cities out of raw primitive `Part` boxes, and NEVER film lone buildings on empty green `Baseplate`s. Follow ALL **`1,800` unique hard-coded rules** inside `references/my-notes/`:
> - `ROBLOX_CATALOG_DESIGN_BIBLE.md` (**100 Character + 100 Set** rules)
> - `ROBLOX_ENVIRONMENT_REALISM_100.md` (**100 City/NPC/Vehicle/Realism** rules)
> - `ROBLOX_FINAL_TWEAKS_VERIFICATION_100.md` (**100 Tweaks & Verification** rules)
> - `ROBLOX_TWO_WORLD_BLUEPRINTS_200.md` (**100 Modern City + 100 Medieval/Fantasy Kingdom** blueprints)
> - `ROBLOX_CAST_30_AVATARS_300_NOTES.md` (**10 Main Cast live-verified IDs + 20 Unique NPCs = 300 avatar notes**)
> - `ROBLOX_ANIMATION_DIRECTION_500.md` (**500 Professional Autonomous Animation Direction notes** across 20 disciplines!)
> - `ROBLOX_400_CRITICAL_FIXES.md` (**400 Post-Mortem Critical Fix Notes**: `100` Face-First Smooth Camera & Raycast Obstruction · `100` Logical Set Building & Interior Prop Placement · `100` Natural R6 Walk/Sit/Guard-Line/Welded-Tool Logic · `100` Literal Story-Beat Interactions & Situation-Matched Emotions!)
>
> **Autonomous Zero-Micromanagement Director Law:** When the user gives only a premise/script, automatically apply the full `500`-note direction brain (Disney/R6 principles, `0–5s` peak-action hook, `<=1.55s` ping-pong cuts, `180°` axis, `BACK<=60°`, `1.8s` max face hold, pre-action `-0.05s` face lead, blinks/lip-sync/crowd mirroring, `hitstop`+shake, J/L-cuts + `0.3s` silence drop before twist, `SetMood` lighting shifts, `ui_cards`+elastic pre-cached captions, `choice_poll_grid` ending, `verify_oakridge.luau` + `frame_qc.py` = `0` errors) without making the user direct every shot. Always use **`search_asset` + `insert_asset` + `HumanoidDescription`**, virus-strip scripts on every import, and keep **classic R6 boxy body for all female characters**.
Our local pipeline supports **BOTH** paths, with all `@PetersGang` calibration fixes **hard-coded**:
- **Primary Studio-Native Automated Path (PROVEN 2026-12-23 on Intel UHD Graphics):**
  - Build scenes, `SurfaceGui` signs, classic R6 cast, and `RenderStepped` multi-cut camera director directly in Studio via `Roblox_Studio` MCP `execute_luau` + `start_stop_play`.
  - **Known MCP limit:** `video_capture` returns `NoDeviceSupport` on Intel(R) UHD Graphics (both portrait Device Simulator and default desktop viewport).
  - **Verified zero-manual-recording workaround:** Keep viewport in default landscape (`1920×1032` Studio window, `1759×827` viewport), set `Workspace:SetAttribute("RotateForCapture", true)` in `LocalScript` to roll the camera **`+90°` (`CFrame.Angles(0, 0, math.rad(90))`)** at **`FieldOfView = 42–43°`** (equivalent to `~68.5°` portrait vFOV), then capture real-time **`60 fps` CFR** via:
    `ffmpeg -y -f gdigrab -framerate 60 -draw_mouse 0 -i "title=<Place> - Roblox Studio" -t <secs> -vf "crop=1450:816:155:140,transpose=2,format=yuv420p" -c:v libx264 -preset ultrafast -crf 14 -fps_mode cfr -r 60 studio_raw_9x16.mp4`
  - **Measured proof result:** `816×1450` true `9:16` zero-UI-chrome / zero-border (`~45.2` real unique GPU fps @ `60` CFR, `mean_luma=185.7`), **3.1× sharper** than cropping a vertical strip from landscape (`462×822`). Pipe directly through `ui_cards.py` + `post.py` + `mix.py` (`-9.5 LUFS` true stereo, `-1.1 dBTP`) + `frame_qc.py` → **`1440×2560 @ 60 fps` BT.709 faststart**. (For long `100–135s` Shorts, either record in one continuous pass or stitch scenes seamlessly; pre-cache word-caption RGBA sprites per word before full-length 2K60 post-encode to run ~10× faster than per-frame Pillow blur.)
- **Unattended Backup Path:** **Blender 5.3 EEVEE (`town-story-engine-main`)** via `make_video.py` below with all hard-coded gates ON (`0` errors required before publishing).

---

## 1. Hard-Coded Non-Negotiable Specs (ZERO Errors Tolerated)

| Gate | Hard-Coded Standard | Enforced By |
|---|---|---|
| **Aspect / Resolution** | `9:16` Shorts (`1080×1920` native → **`1440×2560` 2K** VP9/AV1 upscale) · Long-form `2560×1440` | `make_video.py final`, `post.py:encode`, `frame_qc.py` |
| **Frame Rate** | `30 fps` staging/bake (or live Studio `60 fps` CFR) → **`60 fps`** smooth export (`--out-fps 60`) | `plan_story.py`, `gdigrab`, `make_video.py final` |
| **Color & Container** | `yuv420p`, `H.264 High`, `CRF 15`, `BT.709`, `-movflags +faststart`, **clean `silent_clean.mp4` + captioned `out.mp4`** | `post.py:encode`, `story_render.py` |
| **Loudness & Stereo** | **True Stereo 2-ch**, **`-9.5 LUFS`** target (hard fail outside `[-11.5, -7.0] LUFS`), **True Peak `<= -0.1 dBTP`** (`alimiter=limit=0.84:level=false`), `MUSIC_DB=15`, vocal EQ + 2-stage comp | `audio_tools/mix.py`, `frame_qc.py` |
| **Narration Pacing** | `100–140s` = **`4.4 wps` (`255–285 WPM`)** · `35–50s` = **`5.0 wps` (`300–322 WPM`)** | `audio_tools/narrate.py`, `script_check.py` |
| **Dead-Air Ceiling** | `GAP_SENTENCE = 0.06s`, `MAX_INNER_PAUSE = 0.10s`, `LEAD = 0.00s` (NO gaps > `0.25s`) | `audio_tools/narrate.py`, `vo_prep.py` |
| **Captions** | Sanitized UTF-8 (zero `□` tofu glyphs!), `Fredoka Bold` lowercase white, `stroke=3.8/540`, `shadow=155`, elastic overshoot pop (`0.76→1.07→1.0`), shrink `>70%` W, pre-cached RGBA word sprites for `10×` faster 2K60 post | `bounce/tools/post.py` |
| **Camera Pacing** | Auto-cut **`<= 1.55s`**, never repeat same shot size twice in a row, `BACK <= 60°`, default continuous `push` (`0.20`–`0.45`), `<= 2.2s` hard check limit, `mot03 >= 16.0` | `plan_story.py`, `shot_check.py`, `make_video.py check` |
| **Studio Capture** | `RotateForCapture=true` (`+90°` roll, `FOV=42–43°`) + `ffmpeg -f gdigrab -framerate 60 -draw_mouse 0` + `crop=1450:816:155:140,transpose=2` → `816×1450` zero-chrome `9:16` (`>=65%` unique frames) | `SKILL.md` §0 |
| **Lighting & Grade** | `LightingStyle = Realistic`, high-key bright `day` (`luma 125–165`, `Bloom Threshold >= 1.50`), vivid readable indigo `night` (`45–60%` lit windows), `gothic_neon`, `storm`, `green_damp=0.05`, soft knee `0.86`, subtle head emit `0.08`, radial vignette flashes | `sets.py`, `grade.py`, `rbx_import.py`, `blender_render.py` |
| **World Type 1 (Modern City)** | **`2,048×2,048` studs**, `7` districts, `14–18` skyscrapers, `22–28` mid-rises, `32–40` varied houses, `16–22` storefronts, `260–340` trees, `~40–60` pets/wildlife, **`75–110` NPCs (`20–35`/shot)**, `45–60` parked + `12–18` moving cars, utility poles/wires/crosswalks/hydrants, `360°` skyline closure, `25K–45K` parts (`<=15K`/view) | `ROBLOX_TWO_WORLD_BLUEPRINTS_200.md` |
| **World Type 2 (Medieval Fantasy)** | **`2,400×2,400` studs**, concentric castle ridge (`+95–140` studs) + walled town + farms + dragon mountain ring, `160–220`-stud keep, `8–12` towers, moat/drawbridge, `24–32` half-timber homes, `12–16` market stalls, tavern/forge/cathedral/wizard spire, `450–600` trees + crops, horses/carriage/livestock/dragon, **`85–120` NPCs**, `10–12` interiors, zero modernity, `30K–50K` parts (`<=16K`/view) | `ROBLOX_TWO_WORLD_BLUEPRINTS_200.md` |
| **30-Avatar Catalog Cast** | **`10` Main Cast** (live-verified Catalog IDs: `Kai`, `Sam`, `Maya`, `Leo`, `Ash`, `Nora`, `Mom`, `Dad`, `Principal Vance`, `Zoe`) + **`20` Unique Diverse NPCs** (`#11–#30`), **0 duplicate hairs**, **0 twin-clones**, live `AvatarEditorService:SearchCatalog` + `HumanoidDescription` R6 | `ROBLOX_CAST_30_AVATARS_300_NOTES.md` |
| **Asset Hygiene & Auditor** | Virus-strip `100%` of imported scripts (allow only built-in R6 `Animate`), strip dead archived IDs, `Raycast` grounding (`feet <= 0.15`, `wheels <= 0.25`, `acc <= 2.2`), zero `"PREFIX/SUFFIX/CHESTERFIELD/HAPPY BIRTHDAY"`, 5-angle + aerial visual audit (`TOTAL_FAILS=0`) | `roblox/verify_oakridge.luau` |
| **VFX Library** | `dust`, `sparkle`, `impact`, **`rain`**, **`splash`**, **`shower`**, **`lightning_bolt`**, `flash` (point light + radial vignette) | `bounce/render/sets.py`, `ReplicatedStorage/VFX` |
| **Diegetic UI Cards** | `phone_chat_card`, `phone_order_card`, `yt_channel_card`, `rank_board`, `hud_alert`, `text_sign`, `event_banner`, `handwritten_note`, `choice_poll_grid` | `bounce/tools/ui_cards.py` |
| **Pixel QC Gate** | Hard exit `1` on ANY flat wall-clip (`sd < 9`), dark crushed clip (`luma < 22` & `sd < 18`), tofu glyph, missing frame, or audio LUFS/TP fail | `bounce/tools/frame_qc.py` |
| **Script / Title Gate** | Hook `<=12w` (`15w` max), zero banned openers/morals/`"MC"` literal, `"but"` reversals, exact numbers, ending poll/question/twist, title **`<=6w` + 1 ALL-CAPS + 1–2 emojis**, NO `#shorts`, NO `Part 2/3`, NO `What If`/`POV` in title | `bounce/tools/script_check.py` |
| **YouTube Upload** | Category = **`Gaming` (`categoryId: 20`)**, blank description (or 1 poll line), `tags: []`, **Auto-Dubbing ON** (`10–20` languages), `status: "draft"` safety lock until `"approved"` | `daily_queue_template.json` |
| **Female Body Rule** | **Always classic R6 boxy body** (`Torso 2×2×1`) for ALL `13` female cast & female NPCs (`Sam`, `Maya`, `Nora`, `Mom`, `Zoe`, etc.) — sharp high-res classic clothing templates, NEVER `women_curvy_2` | `verify_oakridge.luau`, `ROBLOX_CAST_30_AVATARS_300_NOTES.md` |
| **Autonomous Direction** | **`500`-note zero-micromanagement Director brain** across `20` disciplines (`0–5s` peak-action hook, `<=1.55s` cuts, `180°` axis, `BACK<=60°`, `-0.05s` face lead, `1.8s` max face hold, hitstop/shake, J/L-cuts, `0.3s` twist silence drop, `SetMood` lighting, `choice_poll_grid` ending) — auto-applied from premise/script alone (`1,800` total rules) | `ROBLOX_ANIMATION_DIRECTION_500.md` |
| **400 Critical Fix Laws** | **Face-first front/3-4 cams** (Catmull-Rom + quintic ease, 5-ray obstruction sweep, zero bush/water/roof/bar/pole clips) · **Logical interior rooms** (no outdoor beds/cube boots; 4-corner raycast prop grounding) · **Natural R6 logic** (stride-linked walks, non-clipping seated King, `6–8` lined spear guards, welded pickaxes/brooms/chains on `100%` of rigs) · **Literal story-beat staging & 12-face emotions** (guards physically holding Milo, Zoe physically blocking Kai, ZERO default `:)` on tragedy, `56`-beat contact-sheet audit before encode!) | `ROBLOX_400_CRITICAL_FIXES.md` |
| **Studio v5 Proven Laws** | **Forward `FacePlate`** (`Z=-0.638*scale` clears `1.25×` rounded R6 head mesh so mouths/teeth/eyes never clip) · **Throne/chair orientation check** (`BackFrame.Z < Seat.Z`, backrest squarely behind King) · **Hair & crown ray/offset audit** (`rel.Y ≈ 0.30–0.40`, never double-lift `>0.45`) · **Zero-float grounding pass** (check walls/keep/drawbridge/stalls/coins/chests/rigs against exact floor Y, `gap <= 0.05`) · **Low-TDP 60fps capture** (Client-only hide unused worlds, dirty-checked `setFace`/`setRigVis`, `PLAY_SPEED=0.5` slow-mo → `2×` speedup, `16 Mbps` H.264 High export) · **Zero-delay lighting** (constant `ClockTime`, instant GPU `ColorCorrectionEffect` mood grades, pre-warm next shot's set FX `2.5s` ahead!) | `SKILL.md` §0 |

---

## 2. Script Formula (Proven 2M–16M-View Blueprint)

1. **Length lanes:**
   - **Primary (`100–135s`):** `440–600 words` (`4.4–4.7 wps`) — maximizes watch time & RPM.
   - **Comedy Sprint (`37–48s`):** `190–245 words` (`5.0–5.3 wps`) — ultra-high loop velocity.
2. **Title rules:** `3–6 words` (avg `4.9`), **1 ALL-CAPS power word**, **1–2 tone emojis** (`💀😭😳⚡🔥😈😱💘`), **NO `#shorts`**, **NO `Part 2`**, **NO `What If`**. Examples: `Don't Splash 💦`, `Dad ABANDONED Us 😭💪`, `Born With an EMOJI 🙂`.
3. **Top proven clusters:** `Crush/Social Triangle`, `Family Abandonment`, `Anime Power Parody`, `Forbidden Rule + Monster`, `Body Curse/Emoji`, `Rank/Economy`, `Interactive Challenge/Guess`, `Role Reversal`.
4. **Beat spine (`100–135s`):**
   - `0–3s`: Hook rule + consequence (`<=12w`) with **frame-0 big action + oversized anomaly prop**.
   - `3–12s`: **3 rapid visual examples** (punishment shown by `t<=6s`!).
   - `12–28s`: `"Except me!"` ironic disadvantage + loophole trivia planted.
   - `28–42s`: Loved one/crush/sibling at physical or emotional risk + villain with a face.
   - `42–75s`: Plan A fails → **BUT** reversal → Plan B almost works → crisis worsens (clock/counter/rank board).
   - `75–92s`: `"That's when I noticed..."` realization + active action climax (using loophole + Act 1 prop callback!).
   - `92–115s`: Twist/gag button + **`<=12w` comment-poll / moral-dilemma / favorite-pick question** (drives `10–15×` comments!).
5. **Hard ending:** Stop `0.08s` after final syllable. No fade-out, no moral lecture.

---

## 3. Standard Zero-Error Command Sequence

```powershell
Set-Location 'c:\Users\aryan\Downloads\town-story-engine-main'

# 1. Create clip
py -3.12 make_video.py new <slug> --script <script.txt>

# 2. Lint script + title + category (MUST exit 0!)
py -3.12 bounce/tools/script_check.py bounce/clips/<slug> --title "<Title>" --category Gaming --strict

# 3. Synthesize / prep voice (0.06s gaps, 4.4 wps; or drop pre-recorded vo_raw.mp3 + keep user music untouched!)
py -3.12 make_video.py voice <slug> --target 105

# 4. Stage plan.json (3-5 distinct sets, 1+ ui_cards sign/phone, cast lore from references/my-notes/LORE.md, <=1.55s cuts)
py -3.12 make_video.py check <slug>   # MUST print 0 problem(s) & exit 0!

# 5. Fast preview + strict QC gate
py -3.12 make_video.py preview <slug>
py -3.12 bounce/tools/frame_qc.py bounce/clips/<slug> --fps 30 --strict

# 6. Visually inspect contact sheets via read_file BEFORE final render!

# 7. Final 2K 60fps master (1080x1920 -> 1440x2560 @ 60fps, BT.709, faststart, -9.5 LUFS stereo)
py -3.12 make_video.py final <slug>
py -3.12 bounce/tools/frame_qc.py bounce/clips/<slug> --min-height 1080 --strict
```

---

## 4. Cast & Upload Rules
- Always consult `references/my-notes/LORE.md` for permanent cast silhouettes & personality gags, and `references/my-notes/what-works.md` for live retention metrics.
- Never push unapproved drafts to YouTube auto-uploader (`"status": "approved"` required in `daily_queue.json`).
- Keep **classic R6 bodies** for all female characters.
- After publishing, log `48h` metrics (`Views | Stay% | AVD% | Like% | Comment%`) back into `references/my-notes/what-works.md`.

---

## 5. Credits
- **Created & maintained by:** **YTLabs**
- See [CREDITS.md](CREDITS.md) for full attribution details.
