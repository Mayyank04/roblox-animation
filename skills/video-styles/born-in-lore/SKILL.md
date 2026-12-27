---
name: born-in-lore
description: >-
  Born in Lore 2D graphic-novel and chibi storytelling video generator (1920x1080 @ 30fps MP4).
  Given a Topic and Target Duration, writes a 2nd-person script (155-162 WPM classic or 200-240 WPM high-retention),
  synthesizes audio with word-level timestamps, and renders deterministic pure-code 3D-in-2D cel-shaded & ink-outlined
  animation (Three.js + HTML5 Canvas 2D + Playwright + FFmpeg) matching the Titus-era 2.0 & studio-quality rules.
---

# Born in Lore — Studio-Grade 3D-in-2D Graphic-Novel & Chibi Storytelling Skill

Skill directory: `<skills-dir>/born-in-lore` (e.g., `~/.gemini/config/skills/born-in-lore`)  
Projects should live in a dedicated workspace subfolder (e.g., `./<project-name>/` or `~/.gemini/antigravity/scratch/<project-name>/`).
Starter runtime assets (`vendor/three.min.js`, 5 bundled `@font-face` fonts, sample sky plates, `scene_template.html`, `render_template.py`, `build_audio_template.py`, `requirements.txt`, `setup.ps1`/`setup.sh`) are bundled inside **`template/`** so any device reproduces studio results offline.

## Required Reading Before Execution

1. **[STUDIO_QUALITY_RULES.md](STUDIO_QUALITY_RULES.md)** — **MANDATORY** studio-grade rules for literal line-to-visual cuts, exposure/anti-washout math, sculpted 20+ detail character clothing/armor, UV scaling, prop/tree/roof craft, retention hooks, per-cut Foley SFX, and the 8-point post-render self-critique gate.
2. **[BORN_IN_LORE_STYLE_GUIDE.md](BORN_IN_LORE_STYLE_GUIDE.md)** — Core 5-phase execution protocol, 2nd-person script formula, 4-tier character system, motion/camera/transition grammar, color palettes, 5 lighting grades, DOF, and self-audit checklist.
3. **`measured_notes/`** (`part1_01-13.md`, `part2_14-26.md`, `part3_27-39.md`, `part4_40-52.md`) — Pixel measurements of all 52 reference frames, each ending in **Engine rules**.
   > **IMPORTANT:** Where `measured_notes/` disagrees with `BORN_IN_LORE_STYLE_GUIDE.md` (specifically on line weights, vignette, callout/bubble geometry, stamp shake, and newspaper spin numbers), **trust `measured_notes/`**.
4. **`references/`** (`01`–`52`) — The 52 reference frames and timing strips cited by number in the guide. Inspect the relevant reference PNGs/JPGs before coding any character rig, background, map, dossier, or UI element.

## Critical Overrides

- **Exclude Source Branding & CTAs:** Reference frames show `@borninlore`, red `B` wax-seal watermarks, `"GHOST · THE COMIC"` source tags, and a mid-roll subscribe/membership CTA. **Strictly exclude all of these** unless the user explicitly provides their own channel handle, badge, or CTA.
- **Deterministic Pure Code & Hybrid 3D-in-2D Architecture:** Zero stock footage, zero film grain, zero `Math.random()` (use seeded `mulberry32(seed)` indexed by `frame`). **Use 2D illustrated plates ONLY for sky and far horizon (`bg_sky_*`)**—NEVER for castles, rooms, halls, or foreground structures. Build **all** architecture, props, and characters in **3D-in-2D** (Three.js `MeshToonMaterial` + `NearestFilter` 3-step `DataTexture` + inverted-hull ink outlines + properly UV-scaled ink-outlined `CanvasTexture` maps).
- **WPM Pacing Modes:** Default natural storytelling pace is **`160–175 WPM`** with `0.25–0.45s` punchline pauses (classic `155–162 WPM`); only use `200–220 WPM` if explicitly requested. Never double-speed TTS (`+32%` + `atempo`).

## Execution Summary

When the user provides a **Topic** and **Target Duration**:
1. Read `STUDIO_QUALITY_RULES.md`, `BORN_IN_LORE_STYLE_GUIDE.md`, and relevant `measured_notes/` + `references/`.
2. Write the 2nd-person present-tense script (target WPM per user preference: `155–162` classic or `200–240` high-retention, median `5–6` words/sentence) following the 5-part pacing arc.
3. Generate narration audio and extract exact word-level timestamps FIRST, then draft a **clause-by-clause visual storyboard + Foley SFX cue sheet** where every spoken action gets its own literal scene/cut.
4. Build the deterministic `1920x1080 @ 30fps` (strictly on 1s) 3D-in-2D engine (Three.js + Canvas 2D) with calibrated exposure, cloned world-space UVs, 10+ details per prop, 20+ details per character/outfit, and real particle physics. Pipe to FFmpeg with layered per-cut Foley + ducked music bed (`-14.2 LUFS`).
5. Run the mandatory `1fps` contact sheet + keyframe zoom **8-point self-critique** from `STUDIO_QUALITY_RULES.md` and fix every flaw (exposure washout, UV stretch, collisions, weak silhouettes, floating feet) **before** delivering.

---

## Born in Lore 2.0 Upgraded Style Spec (Dec 2026 — *Titus* Era)

Apply these v2.0 upgrades on top of the classic 4-tier foundation (unless the user explicitly asks for classic v1):
1. **Foreground DOF Framing:** Open and frame dramatic shots with an **extreme foreground blurred object** (`blur(10–14px)` diagonal weapon blade, gauntlet edge, pillar edge, or cloak shoulder) framing the midground subject and rising layered smoke plumes—**never** overlapping titles, eyes, or banners.
2. **Deep Perspective Architecture & Floor Reflections:** Build **1-point perspective vaulted Gothic halls, stone courtyards, forges, and towering skylines** in 3D-in-2D featuring **glossy floor reflections** and **diagonal volumetric light shafts**.
3. **Metallic Specular Cel-Shading & Dynamic Angles:** Use calibrated 3-tone cel-shading with crisp metallic specular highlights, rivets, and surface trim on armor/masks, plus varied camera angles (**seated throne wide, low-angle forge, over-the-shoulder army clash, back-view facing burning skyline, Dutch tilts**) alongside front busts.
4. **Rich Chibi Continuity:** Keep Tier-1 Chibi head proportions (`1:1.3` baby, `1:2.0` child) for origin scenes, upgraded with **20+ clothing details**, **directional ground cast shadows**, **snowdrifts/mud/pebbles**, **animated rain/snow**, and **detailed 3D-in-2D backgrounds**.
5. **Diegetic Translucent UI & HUDs:** Prefer **high-contrast translucent dark horizontal serif banners** (`rgba(8,10,14,0.86)+` backing, e.g., `"92 YEARS"`, `"LATVERIA · AGE 0"`) and **glowing cyan/emerald HUD reticles** or **CRT tactical schematics** over flat white comic speech bubbles.

### Mandatory 26-Point Production Checklist
1. **4-Tier Separation:** Tier-1 Chibi (`1:1.3` baby, `1:2.0` child), Tier-2 Heroic Adult (`1:6.5–7.0`), Tier-3 `#050507` rim-lit silhouettes, Tier-4 faceless icons.
2. **Calibrated 3-Plane Cel-Shading + 3-Weight Ink:** Low ambient (`0.28–0.48`), controlled key (`0.85–1.15`), true mid-tone skin/steel albedo (zero white blowout), `[55, 145, 255]` `NearestFilter` ramp, inverted-hull ink outlines.
3. **Character Rigidity:** Zero lip-sync flaps, zero idle blinks, zero torso breathing bob on Tier-1/Tier-2 portraits—use 1-frame expression swaps and purposeful clause-synced action poses.
4. **Dynamic Angles + Clause-Synced Cuts:** One literal shot/cut per spoken clause (`0.6–1.8s` cold open); never repeat the same angle back-to-back.
5. **Sculpted 20+ Character & Clothing Details:** Tapered heroic silhouettes (no balloon spheres or box fists), woven cloth textures, collar trims, lapels, scarves + tails, belts + buckles, hip pouches/satchels, sleeve cuffs, gloves/mittens, bordered tabards, knee guards, boots, chestplate seams, rivets, 3-plate angular pauldrons, chains, and clasps.
6. **Foreground DOF Framing (Safe Zones):** Blurred (`9–14px`) foreground objects framing opposite thirds—zero overlap on titles, `(that's you)`, eyes, or banners.
7. **Pure 3D-in-2D Architecture & Props:** 2D plates for **sky/far horizon ONLY** (`bg_sky_*`). Every castle, room, hall, forge, caravan, tent, stair, door, window, barrel, pot, tree, and prop built in Three.js with **10+ distinct details**.
8. **World-Space UV Tiling (Zero Stretch):** Clone/set `repeat.set(w/unit, h/unit)` per mesh so bricks, planks, shingles, and floor tiles stay crisp and square everywhere.
9. **Natural Roofs, Trees & Grounding:** Eaves + scalloped snowdrifts (no beach-ball stripes), jagged asymmetric pine bough clusters (no smooth cones), puddles/stones/tracks + radial contact shadows under all feet and props.
10. **Background DOF Blur & Hierarchy:** Pre-cache distant sky/horizon plates with `blur(7–10px)` and apply subtle tinted haze/lower contrast on far BG walls/towers/props so sharp foreground characters pop cleanly; keep consistent signature eye colors across all rigs.
11. **Heavy Vignette & Zero Grain:** Warm-dark radial vignette (`0.12–0.21` corner/center ratio); zero film grain.
12. **Key-Side-Only Rim Lighting:** 2-tone fire, emerald, or cold moonlight rim strictly on the light-facing arc (never 360° neon glow).
13. **Volumetric Atmospherics & Real Particles:** Diagonal light shafts, overhead spotlight cones, and deterministic physics-driven rain + splash ripples, wind-swayed snow, flame tongues, sparks/embers, and drifting smoke.
14. **Heads Centered Vertically:** Keep character heads at `~42–48%` Y with comfortable headroom (unless intentional wide scale contrast shot).
15. **30.0 fps on 1s + 5-Plane Parallax:** `0.0×` HUD, `0.5×` sky, `1.0×` mid-BG, `1.25×` hero, `1.6×` FG; `+3.2%/s` Ken Burns (subtle Dutch `±2–4°` only on chaos/impact beats).
16. **Measured Easing:** `easeOutBack(s=1.88–1.91)` for pills (`10f`) & bubbles (`9f`), `easeInCubic` (`3f`) for stamp slams, `easeOutCubic` (`25f`) for spinning newspapers.
17. **15 Hz Nyquist Impact Shake:** Alternating-sign X (`(-1)^f`) + `0.84^f` decay + `0.27s` white flash → `#000000` blackout on climax/anvil/explosion hits.
18. **Motivated Transitions + Anchor Beats:** Mix whip-pan blur (`5f`), spark/heat flash wipes (`3–4f`), mist/smoke wipes (`6f`), and soft cross-dissolves (`8–10f`) alongside action-matched hard cuts, `29f` VHS `<< REW` (50/50 double exposure + `3px` scanlines every `30px` + 3 cyan/red bars), and `52f` Black Chapter Cards (`6+10+24+9+3`). Use move-land-hold camera eases instead of constant linear zoom drift.
19. **Diegetic v2.0 High-Contrast Overlays:** Dark-backed (`≥0.86` alpha) horizontal serif banners, glowing cyan HUD reticles, green CRT schematics.
20. **Bundled `@font-face` (Zero Subtitles):** `Pirata One`, `Alfa Slab One`, `Cinzel`, `Montserrat`, `Alegreya Italic`; never add narration subtitles.
21. **2nd-Person Cadence (`155–162` classic / `200–240` high-retention WPM):** Median `5–6` words/sentence, rhetorical questions (`~1/min`) + micro-pauses + `1–4` word hammer drops, zero gore (symbolic silhouettes/flashes).
22. **5-Part Pacing Arc & Retention Hooks:** Fast literal cold open (`0–5s` power → action → spectacle) → VHS rewind emotional contrast → chaptered escalation → pre-climax breather → `2×` climax acceleration → loop/title payoff.
23. **Pattern Interrupts Every `2.5–4.0s`:** Alternate shot scale, color temperature (warm furnace ↔ cold moon ↔ emerald magic), and motion energy.
24. **Broadcast Mix (`-14.2 LUFS`):** `+8.1 dB` VO-to-bed delta; bed swells `+3–4 dB` inside `52f` Chapter Card silences.
25. **Spaced, Weighty SFX & Pre-Triggered Foley:** Avoid back-to-back micro-SFX spam — anchor on ~6–10 earned hero moments per 40s with breathing room around narration, set-matched ambience beds (wind, rain, furnace crackle), and pre-triggers: impacts `-1f`, explosions/thunder `-2f`, whooshes `-4f`.
26. **Mandatory 8-Point Self-Critique Gate:** Inspect `1fps` contact sheet + keyframe zooms before delivery and fix exposure, UV stretch, collisions, silhouettes, grounding, framing, and SFX sync.

