# Roblox Final Tweaks & Full-Pipeline Verification Bible (100 Notes)

> **Extends:** `roblox_catalog_200_notes.md` (`200`) + `roblox_environment_realism_100_notes.md` (`100`) → **`400` total unique production rules**.
> **Purpose:** Turn the *Oakridge* city block (`Place1`) + automated `60 fps` capture + Python post pipeline into a **zero-error, audited, repeatable factory** before filming any full `100–135s` Short.

---

### 1. Immediate *Oakridge* City Spot-Fixes (1–10)
1. **Fix rear-face `"PREFIX NAME SUFFIX"` blade text** — inspect all `SurfaceGui` + `TextBox` + `TextLabel` descendants on both sides (`Front`/`Back`) of every `StopSignBlade` so reverse `180°` shots read **`MAPLE AVE`** / **`OAK ST`** cleanly on both faces.
2. **Pull `Car_11_Bravado` 2–3 studs back from porch steps** — nudge `Car_11_Bravado` forward onto `Maple_404_House2`'s concrete driveway so its bumper clears the porch column with realistic walking space.
3. **Label the blank `BrightClassroom` whiteboard** — inspect `MeshPart`/`UnionOperation` names inside `BrightClassroom` directly (ignoring the rigid `Color > 0.85` filter) and attach crisp `SurfaceGui` lesson text (`"POP QUIZ TODAY! 100% = NO HOMEWORK"`).
4. **Clean or toggle `LockerHallway` `"HAPPY BIRTHDAY!"` wall text** — hide or replace the baked Creator Store celebration letters so normal school-day episodes don't accidentally show a permanent birthday banner.
5. **Fix `"MPH"` orphan line-wrap on `OakridgeMarquee`** — shorten subtitle slightly (`"GO EAGLES • 20 MPH ZONE"`) or widen label box so `"MPH"` never wraps awkwardly alone onto line 2.
6. **Verify `CornerCafe_NorthWest` & `Bakery_EastStrip` lot alignment** — inspect both North-flank shops from street level confirming doors open cleanly toward `Oak St` sidewalks with zero grass floating gaps.
7. **Dress far outer aerial grass corners (`>400` studs)** — place wide wooded forest aprons and distant highway strips behind the `SkylineBlock` ring so even extreme drone shots (`150+` studs high) never reveal sharp green square corners.
8. **Re-brand `"CHESTERFIELD SCHOOLS"` bus text to `"OAKRIDGE UNIFIED"`** — cover or swap the side decal on `ThomasSchoolBus` so school building, marquee, jerseys, and bus share one unified fictional town name.
9. **Align curb ramps flush at both `Oak St` intersections** — verify every yellow ADA tactile pad touches both the sidewalk (`y = 0.42`) and ladder crosswalk stripe (`y = 0.13`) without vertical steps or gaps.
10. **Save `Place1` permanently as `Oakridge_Master_v1.rbxl`** — persist the unsaved Studio session (`persistedToCloud = false`) to local disk immediately so this `119`-script-stripped city master is never lost on a crash or restart.

### 2. Automated Geometry, Grounding & Collision Audits (11–20)
11. **Automated car-vs-building bounding-box overlap sweep** — run a Luau check testing every model in `OakridgeVehicles` against `OakridgeCity` and `SchoolDemoSets`, printing any overlap `> 0.3` studs.
12. **Wheel-to-asphalt `Raycast` gap check (`<= 0.08` studs)** — cast rays down from each car's four lowest wheel corners to guarantee zero floating hover-cars and zero half-sunk rims.
13. **Sneaker-to-surface `Raycast` gap check (`<= 0.06` studs)** — test all `21` characters' left/right leg bottoms so every shoe rests solidly on grass, sidewalk (`0.42`), cobblestone (`0.44`), classroom (`0.69`), or hallway (`1.02`).
14. **`Accessory` head-distance sanity check (`<= 2.2` studs)** — verify zero hair, glasses, hats, or backpacks drifted off their rig during `Edit` placement or `Clone()` duplication.
15. **Stray-part-at-origin & runaway-coordinate sweep** — scan `Workspace:GetDescendants()` flagging any `BasePart` sitting at `Y < -50` or `|X| / |Z| > 900` left behind by broken Creator Store packs.
16. **Coplanar `Z-fighting` flicker detector (`|Δy| < 0.025`)** — compare overlapping flat road stripes, crosswalks, patches, and sidewalk rugs so no textures strobe wildly during camera pushes.
17. **Unanchored loose-part audit before Play mode** — assert `Anchored == true` on every static building, sign, tree, bench, hydrant, utility pole, and parked car so physics never explodes the town on frame 1 of Play!
18. **Small-clutter `CanCollide = false` hygiene pass** — disable collision on leaves, twigs, notebook papers, cans, tiny flowers, and overhead wires so cameras and rigs never snag.
19. **`Motor6D` joint integrity audit on animated rigs** — assert every acting hero rig retains enabled `Neck`, `Left/Right Shoulder`, `Left/Right Hip`, and `RootJoint` `Motor6D`s prior to Play animation!
20. **Duplicate overlapping clone detector (`dist < 0.5` studs)** — catch accidental double-pasted cars, trees, benches, or streetlamps sharing the exact same coordinates.

### 3. Script Security, Console Hygiene & Asset-Load Verification (21–30)
21. **Deep malicious-code signature grep across all models** — scan any leftover script source for `loadstring`, `getfenv`, `setfenv`, `require(%d+)`, `HttpService`, `InsertService`, or obfuscated hex payloads.
22. **Strict Play-mode script allowlist** — confirm ONLY our own verified director/traffic/ambient scripts exist inside `StarterPlayerScripts` and `ServerScriptService` (zero mystery free-model scripts left!).
23. **Clean `get_console_output` error gate (`0` red errors)** — run a 5-second Play smoke test and require zero runtime Lua stack traces, nil-index errors, or infinite-yield warnings.
24. **Purge archived/403 `rbxassetid://` dead assets** — strip the unused archived bus/hallway `Sound` and `Decal` IDs (`2904200756`, `4707920134`, `1596016802`, etc.) so Studio loads silently with zero failed-asset spam.
25. **`ContentProvider:PreloadAsync` texture-readiness check** — preload all visible cast clothing, UGC hair meshes, faces, and set decals before rolling `gdigrab` so frame `0` never pops blurry or grey!
26. **Zero `"Content Deleted"` grey-shirt pixel audit** — inspect close-up renders checking clothing torso RGB variance (`std > 12`) to catch moderated/deleted blank Catalog templates automatically.
27. **`HumanoidDescription` live-resolve verification** — assert every `Shirt`, `Pants`, `Hair`, and `Accessory` ID in `CastManifest.json` loads successfully with `pcall` and prints exact fallback alerts if Roblox removes one.
28. **`StreamingEnabled` skyline protection check** — verify distant `SkylineBlock` and `DowntownTower` assets never vanish mid-shot during fast camera teleports (`ModelStreamingMode = Persistent` or `StreamingEnabled = false` for filming!).
29. **Zero Roblox UI leakage check in Client Play mode** — verify `CoreGui`, `TouchGui`, `Freecam`, player nameplates, and `SelectionBox` outlines are ALL `Enabled = false` / hidden before recording.
30. **Clean `StarterGui` audit** — confirm zero leftover debug HUDs, free-model credit popups, or `"DONATE"` GUIs appear anywhere in the running Client viewport.

### 4. Lighting, Exposure, Color & Material Calibration (31–40)
31. **Per-zone exposure balance verification** — compare mean luma separately on `Oakridge Exterior`, `BrightClassroom`, and `LockerHallway` so switching rooms mid-Short never blinds or darkens the viewer (`luma 125–165` daytime target).
32. **Automated histogram clipping check** — assert `< 15%` of pixels hit pure white (`>= 252`) and `< 20%` crush pure black (`<= 15`) on every camera anchor render.
33. **Pin filming graphics to max (`EditQualityLevel` / `QualityLevel = Level21`)** — verify soft shadows, crisp glass reflections, and high-res textures render at peak fidelity during `gdigrab` capture (restore afterward!).
34. **Skin-tone lighting sanity test (lightest + darkest cast)** — compare `Sam_F_R6` (ivory) and `Leo_BF` (espresso) side-by-side in sun AND portico shade to ensure both read crisp, warm, and well-sculpted.
35. **Glass & floor specular glare cap** — lower `Reflectance` (`<= 0.15`) on marble floors and white walls if ceiling lights produce distracting white laser streaks down corridors.
36. **Color-correction saturation ceiling (`<= 0.25`)** — verify faces never turn radioactive orange and brick walls stay natural warm terracotta rather than neon red.
37. **Single solar azimuth consistency check** — confirm shadow directions on `Oakridge High`, `ThomasSchoolBus`, houses, poles, and NPCs match seamlessly across every exterior camera angle.
38. **Dark/night emissive halo test** — test the `"cool_night"` and `"gothic_neon"` presets once on *Oakridge* confirming window glows, streetlights, and neon signs bloom softly (`Threshold >= 1.50`) without smearing nearby faces.
39. **Zenith skybox seam check** — tilt camera straight up (`+65°`) verifying clouds and sky gradient blend seamlessly with zero visible cube edges.
40. **Thumbnail-size (`270×480`) mobile legibility test** — downscale key hero screenshots to tiny phone-feed size and confirm main character, conflict prop, and title-worthy focal point pop in `< 0.5s`!

### 5. Character Acting, Expression & Continuity Verification (41–50)
41. **16-expression + meme face UV alignment audit** — cycle every decal onto `Kai_MC` and `Sam_F_R6` in a tight front shot verifying centered eyes/mouths and zero neck/chin overlap.
42. **Automated classic-R6 female body assertion** — Luau script asserts every female rig (`Sam`, `Maya`, `Nora`, `Mia`, `Mom`, female extras) has classic `R6` (`Torso.Size == Vector3.new(2,2,1)`) and zero curvy bundle meshes.
43. **Randomized blink phase audit** — inspect 10 seconds of held acting verifying actors blink naturally at staggered offsets (never synchronized robotic blinking).
44. **Audio-envelope mouth-sync lag check** — verify talking face-flap cycles land tightly inside quoted character dialogue timestamps (`±0.05s`) and stop immediately on narrator lines.
45. **Pre-action expression lead check (`1–2` fr early)** — verify shock/angry face flips happen slightly *before* arms shoot up or torsos recoil for snappy comedic feel.
46. **Forehead-bangs & hair-occlusion test** — shoot extreme close-ups (`xclose`) of ALL 5 core characters confirming UGC hair strands never hide pupils or eyebrows.
47. **Arm-and-prop face-clearance audit** — verify waving hands, held phones, microphones, or backpacks never slice straight across a speaker's face during dialogue lines.
48. **Left/right `180°` axis continuity check** — verify speaker A stays screen-left and speaker B stays screen-right across shot/reverse-shot dialogue inside each scene.
49. **Persistent story-state continuity audit** — confirm wet hair, cake splats, soot, bandages, or swapped outfits stay ON across subsequent cuts until the script resolves them.
50. **Hero-vs-extra uniqueness check** — confirm zero background NPCs accidentally share the exact hair + shirt combo of `Kai`, `Sam`, `Maya`, `Leo`, or `Ash` inside the same Short.

### 6. Camera Director, Motion & Framing Verification (51–60)
51. **First-frame upright orientation check (`transpose=2`)** — inspect frame #1 of every raw `gdigrab` take confirming sky at TOP, road at BOTTOM, text left-to-right (never upside-down or mirrored!).
52. **Rolled `FieldOfView` portrait equivalence check** — verify `RotateForCapture=true` (`42–43°` landscape) frames identically to native `9:16` (`~68.5°` vFOV) without chopping shoulder edges or signs.
53. **Camera-rail `Raycast` wall/roof/tree-trunk sweep** — sample 10 points along every camera `Lerp` / `Orbit` trajectory checking zero collisions with houses, bus, streetlights, or tree branches!
54. **Shot-duration & cut-rate telemetry check** — compute cut spacing from `director` log verifying avg cut **`<= 1.55s`** (with zero dragged `> 2.5s` static holds except intentional climax beat!).
55. **Consecutive shot-size alternation check** — confirm no two back-to-back shots repeat identical framing size (`wide → close → insert → medium → worm → two-shot`).
56. **First-3-second hook motion energy gate (`mot03 >= 16.0`)** — measure OpenCV pixel delta over frames `0–180` ensuring frame 1 blasts straight into motion, action, and rule reveal!
57. **Safe middle vertical zone check (`y = 20–68%`)** — verify hero faces sit cleanly inside mobile's visible middle band away from YouTube Shorts right-side buttons and bottom title bar!
58. **`ui_cards` top-band headroom verification (`top 18%`)** — verify `hud_alert`, `phone_chat`, and `choice_poll_grid` overlays never overlap character heads or `OAKRIDGE HIGH` signs.
59. **Caption floor-band readability check (`y = 70–84%`)** — ensure captions sit against calm asphalt/floor/cobblestone with crisp ink outline, never blocking props or faces.
60. **Live `RenderStepped` smoothness check (`dt <= 0.030s`)** — log average & worst-case frame delta inside Play mode ensuring Intel UHD sustains `>= 35–50` unique real GPU fps during full-city capture!

### 7. Automated Capture (`gdigrab`) & Encoding Verification (61–70)
61. **Maximized unobstructed Studio window check** — verify `Place1 - Roblox Studio` fills `1920×1032`, not minimized, not overlapped by Antigravity/Discord/Explorer during live `gdigrab`!
62. **Cursor & popup hygiene check** — keep `-draw_mouse 0` enabled and turn Windows `Do Not Disturb` ON so toast banners or mouse cursors never photobomb a take!
63. **Zero-border crop pixel test (`crop=1450:816:155:140`)** — sample `4` edge rows/columns of raw captured PNG confirming ZERO `1px` Studio blue focus border and ZERO top-left Roblox menu icon!
64. **Raw master `ffprobe` assertion** — verify `studio_raw_9x16.mp4` equals exact `816×1450`, `60/1` CFR, `yuv420p`, matching expected duration (`±0.1s`), and playable non-zero bitrate.
65. **Unique-changed-frame ratio check (`>= 65%`)** — detect frozen/stuttered captures automatically before investing time in post-processing!
66. **Multi-segment stitch seam verification** — when concatenating separate scene takes (`school → classroom → hallway`), inspect boundary frames `n-1 / n / n+1` confirming zero black flash or dropped audio click.
67. **Pre-cached word-caption RGBA sprite pipeline** — render each unique word + drop shadow + stroke *once* to a tight cropped RGBA sprite before frame compositing, cutting `120s` 2K60 post-encode time from `~85 min` down to **`< 6 min`**!
68. **Composite at `1080×1920` before Lanczos 2K60 upscale** — draw overlays/vignettes/speedlines at crisp `1080p` first, then run FFmpeg `scale=1440:2560:flags=lanczos,unsharp=3:3:0.35` so encoding finishes fast with razor-sharp VP9/AV1 quality.
69. **Final `out.mp4` container & color tag audit** — verify `1440×2560`, `60/1` fps, `H.264 High`, `yuv420p`, `BT.709`, `-movflags +faststart`, `CRF 15–16`, `aac 48 kHz stereo`.
70. **Dual-export preservation check** — confirm clean un-captioned `silent_clean.mp4` is saved alongside captioned `out.mp4` so translations, re-edits, or compilations never require re-recording Studio!

### 8. Audio, Voiceover, Lip-Sync & Mixing Verification (71–80)
71. **Spoken `WPS` & dead-air verification** — assert narration hits **`4.4–5.0 wps`**, `LEAD = 0.00s`, `GAP_SENTENCE <= 0.06s`, and `MAX_INNER_PAUSE <= 0.10s` (zero sluggish dead pauses!).
72. **Manual `faster-whisper` word-transcript diff** — compare aligned `words.json` against ground-truth script text to catch mishearings (`"this pool"` ≠ `"the spool"`, `"electric cyan"` ≠ `"electric sign"`) BEFORE burning captions!
73. **Pronunciation-map preflight** — verify proper names, acronyms (`IQ`, `VIP`, `NPC`, `MPH`), and numbers read naturally in TTS before locking `vo.wav`.
74. **Frame-accurate SFX sync audit (`±25 ms`)** — check peak waveforms of slaps, splashes, doors, horn honks, and reveals align to the exact contact frame in video!
75. **Frame-0 hook audio punch check** — verify audible voice onset + impact SFX (`whoosh`/`pop`/`boom`) fire inside `0.00–0.12s` with zero quiet pre-roll.
76. **Multi-act music-cue progression check** — confirm music mood shifts cleanly between setup, twist/crisis drop, and climax/ending across `100–135s` Shorts (`music_cues.json`).
77. **True stereo 2-channel & pan verification** — confirm `channels == 2` and non-identical `L`/`R` energy (`|L - R| > 0` during panned SFX/music beds, never collapsed dual-mono!).
78. **Hard `STRICT_AUDIO=1` loudness & true-peak gate** — confirm final MP4 `ebur128` passes **`-11.5 <= LUFS <= -7.0`** (target `-9.5`) and **`TP <= -0.1 dBTP`** (verified `-1.1 dBTP` after our `alimiter=level=false` patch!).
79. **Vocal intelligibility ducking check** — confirm background bed (`MUSIC_DB = 15`) energizes silences without burying quiet consonants when listening on small phone speakers!
80. **Exact A/V ending sync check (`<= 0.05s` drift)** — verify final syllable finishes cleanly with `~0.08s` tail before EOF (zero clipped ending word, zero trailing silence!).

### 9. Captions, UI Cards, Readability & Packaging Verification (81–90)
81. **Zero-tofu UTF-8/BOM glyph scan** — assert zero `\ufeff`, `\u200b`, `\ufffd`, or missing-font `□` boxes across `timings.json`, `captions.json`, and `ui_cards` strings.
82. **Caption single-word width clamp (`<= 70%` W)** — test longest word in the script (`"teleportation"`, `"abandonment"`) confirming auto-shrink prevents side-edge clipping.
83. **Elastic pop animation smoothness test** — step frames `0, 1, 2, 3, 4` of a caption pop verifying crisp `0.76 → 1.07 → 1.0` overshoot with zero position jump.
84. **Bright-sky & white-pavement stroke contrast test** — verify `stroke=3.8/540` + `shadow=155` renders every white word instantly readable over sunny cobblestone, sky, and white classrooms.
85. **Spelling & grammar proofread on burned text** — cross-check every `ui_card`, `SurfaceGui` sign, banner, and title word against typos before final encode!
86. **UI card overflow & padding audit** — inspect `hud_alert`, `phone_chat_card`, `rank_board`, and `choice_poll_grid` confirming zero clipped text, crisp margins, and readable font size on `270×480`.
87. **Mute-watch storytelling pass** — view the finished contact sheet with audio OFF and verify a cold viewer still grasps the world rule, villain, turning point, and ending question!
88. **Strict `script_check.py` title & script gate** — require exit `0`: hook `<= 12w`, zero banned openers/morals/`"MC"` literal, exact numbers, `"but"` reversals, question/poll ending, title `<= 6w` + `1` ALL-CAPS word + `1–2` emojis, NO `#shorts`/`Part 2`/`What If`/`POV`!
89. **Upload metadata lock check** — confirm queue JSON sets `categoryId = "20"` (`Gaming`), `tags = []`, blank/1-line description, and YouTube **Auto-Dubbing ON** (`10–20` languages).
90. **Safety draft-lock verification** — confirm auto-uploader queue defaults to `"status": "draft"` so nothing publishes publicly until explicitly marked `"approved"`.

### 10. Backups, Master Auditor & Continuous Improvement Loop (91–100)
91. **Versioned `.rbxl` & `.rbxm` backup checkpoints** — maintain `Oakridge_Master_v1.rbxl` plus individual `.rbxm` exports (`SchoolCast`, `BrightClassroom`, `LockerHallway`, `OakridgeCity`, `OakridgeVehicles`, `OakridgeInfra`).
92. **Scratch-file disk cleanup post-verification** — delete bloated raw temp PNG dumps and intermediate WAVs after `out.mp4` + `silent_clean.mp4` pass QC so the SSD stays fast and clean!
93. **Intel UHD memory & stability envelope check** — monitor Studio RAM (`<= 3.5–4.5 GB`) and CPU heat during a full `120s` Play run confirming zero crashes or progressive FPS drops.
94. **Live `CastManifest.json` & `SetCatalog.json` sync** — store every verified asset ID, color tint, scale, floor `Y`, virus-check date, and fallback ID in JSON so new Studio places rebuild deterministically!
95. **Post-capture clean-restore verification** — verify Studio returns cleanly to `Edit` mode (`RotateForCapture = false`, `Device = default`, camera upright, `QualityLevel` restored) after every automated recording!
96. **One-click `verify_oakridge.luau` pre-flight auditor** — bundle checks `#11–#23` + `#42` + `#60` into one reusable Luau script returning a structured `PASS / FAIL` scorecard in `< 3` seconds!
97. **Mandatory `10s` dress-rehearsal smoke clip per new set** — record one short `10s` `gdigrab` test (checking lighting, framing, `transpose=2`, FPS, audio) *before* committing to a full `120s` Short!
98. **Final full-episode contact sheet (`sheet_all.jpg`) human sign-off** — scan a `1-fps` contact sheet across the ENTIRE rendered Short catching any 1-second weird glitch, wrong face, or clipped sign prior to upload.
99. **`48h` post-publish metrics log (`my-notes/what-works.md`)** — record `Views | Stay% | AVD% | Like% | Comment% | Trope | Title | Duration` for every Short to scientifically double down on winners!
100. **Monthly asset & trope pruning pass** — retire bottom-20% underperforming premises, replace broken/outdated Marketplace props, and upgrade one reusable set/cast detail pack every week to keep climbing past `1K` into `1M+` Shorts!
