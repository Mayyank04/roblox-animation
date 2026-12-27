# Born in Lore — Studio-Quality Production, Direction & Retention Rules

Companion mandatory reference to [SKILL.md](SKILL.md). Apply **every** section below on every project and cutscene so output stays studio-grade without repeated prompting.

---

## 1. Line-to-Visual Literal Mapping, Pacing & Visual Hierarchy
- **One Spoken Clause = One Literal Cut:** Never hold a single static scene across multiple unrelated action lines (e.g., never sit on one exterior shot for 8 seconds while talking about forging iron, magic, armies, gods, and a throne).
- **Natural Punchy Narration Pacing (Default `160–175 WPM`):** Never stack aggressive TTS speed-up (`+32%` + `atempo=1.13` ≈ `1.49×`). Leave **`0.25–0.45s` breathing pauses** after major punchlines (*"Topple gods."*, *"Empires would burn."*, *"Not steel."*) so weight lands naturally. Only use `200–220 WPM` if explicitly requested.
- **One Hero Focus Per Shot (Anti-Clutter Rule):** Never stack 4+ loud effects at full brightness in one frame (e.g., grimoire + sigil + 3 lightning bolts + orbiting torus hoops + fire + storm clouds). Keep **1 primary hero focal element + 1 subtle supporting accent** so the viewer's eye locks on immediately.
- **Show, Don't Tell Verbs:**
  - Action verb spoken (*forge, shatter, cast, kneel, burn, march, fall*) → show the literal physical pose, prop, environment, and light source performing that verb (e.g., glowing furnace + anvil + sparks + bare hands gripping molten steel mask).
  - Scale noun spoken (*armies, empires, gods, kingdom*) → show massive scale contrast (hero in foreground OTS/low-angle vs. rows of tiny silhouetted soldiers, burning skyline, or towering colossal deity silhouette).
  - Absence spoken (*"No mask. No castle. No army. No crown."*) → trigger one crisp blueprint hologram pop/burst per spoken noun (`4f` radial burst on exit), locked to word timestamps.
- **Cut Variety Rule:** Never cut to the exact same camera angle twice in a row. Alternate: **Wide Establishing → Low-Angle Heroic → Tight ECU → OTS Reverse → Back-View Skyline → Top-Down/Cutaway → Silhouette Impact**.
- **Callback Framing:** Reuse signature locations across beats (e.g., Throne Room opening → Throne Room power return) with shifted lighting, camera distance, or pose so the world feels cohesive.

---

## 2. Exposure, Cel-Shading, DOF Blur & Color Hierarchy
Blown-out white skin, blown white steel, and sharp high-contrast backgrounds ruin cel-shading and feel visually noisy:
- **Background DOF Blur & Atmospheric Separation (Mandatory):** Pre-cache distant 2D sky/horizon plates with **`blur(7–10px)`** offscreen (zero per-frame filter cost!) and apply a subtle **3D atmospheric haze/dim layer (`18–32%` tinted fog/gradient)** + slightly lower saturation/thinner outlines on distant masonry walls, towers, stained glass, and back pines so **sharp foreground characters pop effortlessly**.
- **Consistent Signature Character Traits Across ALL Rigs:** Never switch a character's signature eye color, trim, or key motif randomly across shots (e.g., Doctor Doom's mask eye slits stay emerald green `#56FF95` / `#82FFAC` in **every** scene, including Throne and Forge).
- **Low Ambient Floor:** Keep `AmbientLight` intensity between **`0.28–0.48`** tinted to the scene shadow hue (cool slate-blue for night/snow, warm umber for interiors, deep plum-brown for fire/furnace)—**never** bright neutral grey `0.85+`.
- **Controlled Key Light:** Keep primary `DirectionalLight` intensity between **`0.85–1.15`**. Soften frontal key angle slightly on tight ECUs so shadows wrap cleanly around cheeks/noses instead of cutting a harsh line straight down the center.
- **True Mid-Tone Albedo:** Never feed near-white hexes into `MeshToonMaterial` for skin or metal:
  - Brushed steel armor/mask: **`#6B7480`–`#8A94A0`** base (renders with dark shadow band `#363D46`, mid `#7A8490`, bright highlight `#B8C4D2`).
  - Human/Chibi warm skin: **`#D9A47D`–`#E6B896`** base (never `#F7CEAA` under strong lights, which clips to `#FFFFFF`).
  - Snow: **`#B9C7D9`** cool base (only moonlight highlights hit `#DCE7F5`).
- **3-Step Gradient Ramp:** Use `[55, 145, 255]` (`NearestFilter`) so shadow, mid-tone, and lit planes separate cleanly with zero muddy middle or clipped highlights.
- **Key-Side Rim Light Only:** Place a crisp rim light (`1.4–2.2`) opposite the camera on the key side (orange `#FF7208` for fire, cyan `#7DB8FF` for moon, emerald `#46E882` for magic)—never flat 360° glow.
- **UI & Banner Contrast Guarantee:** All diegetic banners must have a dark backing (`rgba(8, 10, 14, 0.86)` minimum alpha across the text span) plus subtle `0px 2px 6px rgba(0,0,0,0.9)` text shadow so text never washes out against bright rafters, snow, or flames.

---

## 3. Sculpted Character Anatomy & 20+ Clothing Details
Avoid "primitive toy" silhouettes (no balloon spheres for pauldrons, no straight cylinder torsos, no bare boxy fists):
- **Heroic Tapered Silhouette (`1:6.5–7.0`):** Use extruded/beveled/lathed shapes—wide V-tapered ribcage (`1.3×` waist), angled trapezoidal pauldrons (3 overlapping stepped plates), faceted angular hood with pointed peak and draped cheek folds, carved cheekbone bevels on masks, articulated forearm vambraces + cuffed gloves/5-finger fists, flared cloak wings with pleated folds.
- **20+ Distinct Character & Clothing Details Per Rig:**
  - *Adult Rigs:* Woven/pleated cloak fabric texture, draped hood cowl, brushed faceplate/skin + creases, angled brow plates, recessed eye sockets, colored iris + single glint, nose bridge/bevel, mouth/grille bars, perimeter rivets, segmented chestplate + sternum seam + chest rivets, twin embossed clasps, draped multi-link chain, 3-plate overlapping pauldrons, chainmail/textured sleeves, flared gauntlets + wrist cuffs + knuckle guards, **articulated 5-finger hands** (wrist ball, beveled palm, 4 two-segment jointed fingers + opposable 2-segment thumb with scene-matched poses: relaxed/grip/claw/fist/brace — **never cylinder stumps**), heavy belt + buckle, twin hip pouches, bordered tabard/coat skirt, knee guards (poleyns), cuffed boots.
  - *Chibi Rigs (`1:1.3` baby, `1:2.0` child):* Sculpted hair cap with notched bangs & crown tuft, angled brows, glossy 2-catchlight colored-iris eyes, tiny nose & ear creases, textured woven tunic with stitch seams, embroidered collar trim, wrapped scarf with hanging tail, open vest lapels, belt + buckle + belt loops, hip satchel, rolled sleeve cuffs, **mittens with distinct thumb lobe + stitched cuff**, trouser cuffs, laced winter boots with soles.
- **Expression Swaps Over Flaps:** Keep **zero** lip-sync flaps, **zero** idle eye blinks, and **zero** torso breathing bob. Swap expressions cleanly in **1 frame** on emotional beats (calm → narrow-eyed glare → wide shock → clenched shout).

---

## 4. Pure 3D-in-2D Architecture, UVs & 10+ Object Details
- **Sky & Far Horizon Only = 2D Plate (`bg_sky_*`).** All buildings, castles, rooms, halls, furnaces, anvils, wagons, tents, stairs, pillars, doors, windows, barrels, crates, trees, and furniture **must be built in 3D-in-2D** (Three.js + `NearestFilter` toon ramp + inverted-hull ink outlines + procedural ink-outlined `CanvasTexture`).
- **World-Space UV Scaling (Zero Stretching):** Always clone textures per mesh or match `tex.repeat.set(width / unitSize, height / unitSize)` so bricks, wood planks, shingles, and floor tiles stay **square and proportional** on tall towers, thin doors, wide floors, and small crates. Never reuse a `1×1` repeat across vastly different aspect ratios.
- **No Beach-Ball Roofs or Smooth Cone Trees:**
  - Roofs: Add overhanging eaves, gable fascia trim, dark overlapping shingle tiles, and **uneven scalloped snowdrifts** along ridge/eaves.
  - Trees: Build asymmetric, notched, multi-cluster jagged pine boughs (rotated & tilted off-axis), bark texture with knot crevices, root flares, dead lower branches, and uneven snow patches on upper limbs only.
- **Ground Integration & Contact Shadows:** Never let characters or props meet a flat blank grey plane. Add rutted tracks, scattered stones/pebbles, snowdrift mounds, puddles reflecting sky/fire, fallen embers/ash, and **dark radial contact shadows + sharp directional cast shadows** directly beneath every character foot, barrel, wagon wheel, and prop base.
- **10+ Distinct Details Per Prop/Object:** Plank seams, vertical joints, nail heads, corner posts, fascia trim, raised roof ribs, stovepipe chimney + cap, paneled hinged door, iron strap hinges, keyhole plate, protruding brass handle, cross-barred glowing window, shutters, hanging bracketed lantern, balusters/handrail, draped cloth, stairs with stringers, spoked wheels (iron rim, hub, 8 spokes).
- **Safe Foreground Framing:** Blurred foreground DOF objects (`blur(9–14px)` weapon blade, pillar edge, chain, shoulder) must **never** overlap title text, subtitles (`(that's you)`), character eyes, or diegetic banners. Frame corners and opposite thirds only.

---

## 5. Motion, Transitions, Retention Hooks & Viewer Satisfaction
- **Motivated Transitions Between Worlds (Never Hard-Cut Everything):**
  - **Whip-Pan Blur (`5f` horizontal motion smear):** Fast power-escalation cuts (e.g., Throne → Forge, Armies → Gods).
  - **Spark / Heat Flash Wipe (`3–4f` amber bloom):** Out of fire/anvil impacts into arcane/battle beats.
  - **Mist / Smoke Swipe (`6f` emerald/dark plume):** Between dramatic interior/exterior resets (e.g., Gods → Throne Room return).
  - **Soft Cross-Dissolve / Dip-to-Dark (`8–10f`):** Quiet emotional mood shifts (e.g., Caravan → Camp).
  - **Signature Anchor Beats:** Keep **`29f` VHS `<< REW`** (power → vulnerability rewind) and **`52f` Black Chapter Card** (pre-climax silence).
- **Move-Land-Hold Camera Direction:** Avoid endless linear zoom drift on every shot. Ease cameras smoothly into frame, **settle/hold `~0.35–0.50s`** on the spoken punchline so details read effortlessly, then transition out.
- **Pattern Interrupts Every 2.5–4.0s:** Alternate shot scale, color temperature (warm furnace orange ↔ cold moonlit cyan ↔ emerald arcane green), camera motion (push-in, whip pan, slow Dutch drift `±2°–4°` on chaos/gods), and audio texture so viewers never feel visual fatigue.
- **Dynamic Action Poses & Secondary Life:** Drive real **3D limb poses** per clause (hammer swing striking anvil with `1f` white spark flash + `15 Hz` shake; arms raised channeling crackling energy beams; standing defiant facing colossal horizon threats; cloak sway, lantern swing, flickering firelight intensity, drifting ash/snow/rain).
- **Visual Hook Ladder (First 5 Seconds):**
  1. `0.0s–1.5s`: Instant iconic hero power-image + crisp title lockup (no logos/intros).
  2. `1.5s–3.5s`: High-contrast physical action (molten sparks, forging, impact flash).
  3. `3.5s–5.5s`: Spectacle / magic escalation with color-grade shift.
- **Emotional Contrast:** Follow maximum power/scale (*armies, gods, throne*) with maximum vulnerability (*tiny baby in a freezing wooden wagon*) via the `29f` VHS `<< REW` transition—this contrast is what hooks viewers and earns comments/shares.
- **Ending Loop / Payoff:** End on a sharp silhouette + impact flash-to-blackout (`0.27s` white → `0.33s` `#000`) + definitive final visual title/line that pays off the opening hook.

---

## 6. Per-Cut Foley, Sound Design & Mix Spec
Prioritize **clarity and breathing room** — never spam crowded back-to-back micro-SFX hits on every word:
- **Spaced, Weighty SFX Pacing:** Anchor sound design on **~6–10 earned hero moments** per 40s clip (anvil clang, arcane swell, shockwave boom, VHS rewind, crisp hologram pops, Chapter Card silence, finale boom) with natural quiet space between hits so the voiceover leads clearly.
- **Master Target:** **`-14.2 LUFS`**, true peak `-1.0 dBFS`, `48 kHz` stereo.
- **VO-to-Bed Delta:** **`+8.1 dB`** normal; music bed swells **`+3–4 dB`** inside every `52f` Chapter Card silence.
- **Pre-Triggered SFX Leads:**
  - Impacts / hammer-on-anvil / stamp slams / door slams: **`-1f` (`-33ms`)** before contact frame.
  - Explosions / thunderclaps / arcane blasts / gunshots: **`-2f` (`-67ms`)** before `1f` white flash.
  - Whip-pans / risers / UI pops: **`-4f` to `0f`** leading into cut.
- **Continuous Ambience Beds Per Set:** Crackling furnace/campfire bed, howling mountain wind/blizzard, rain patter, vaulted-hall reverb echo, subtle electrical/arcane hum—hard-cut or 3-frame crossfade cleanly with every scene change!

---

## 7. Mandatory Pre-Render & Post-Render Self-Critique Gate
Before delivering **any** MP4, run and verify this 8-point audit on the `1fps` contact sheet + keyframe zooms:
1. **No Blown-Out Cel Planes:** Skin and metal clearly show distinct shadow, mid-tone, and lit bands (not clipped white).
2. **Literal Line Match:** Every spoken action clause has its own matching visual beat/cut.
3. **Zero Stretched UVs:** Bricks, planks, shingles, and tiles look crisp and square on every surface.
4. **Zero UI/DOF Collisions:** No foreground blade, pillar, or flame overlaps titles, `(that's you)`, eyes, or banners; banner text contrast is crisp.
5. **Grounded Feet & Props:** Every character and prop sits firmly on textured ground with contact shadows (no floating edges or flat grey rectangles).
6. **Silhouette Readability:** Characters read instantly in silhouette (heroic taper, clear cape/hood/weapon shape, non-balloon armor).
7. **Heads Framed Cleanly:** Character heads sit around `42–48%` Y with comfortable headroom (never clipped at top edge).
8. **Audio Sync Check:** Every cut, hologram pop, hammer strike, thunderclap, and Chapter Card silence locks tightly to word timestamps.
