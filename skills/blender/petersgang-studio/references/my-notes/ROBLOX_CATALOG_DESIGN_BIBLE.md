# Roblox Catalog Character & Set Design Bible (200 Unique Notes)

> **Hard Reset Rule:** No more building characters, houses, rooms, trees, or cities out of raw primitive `Part` boxes from scratch. Every character and environment uses **real Roblox Catalog / Creator Store assets** (`search_asset`, `insert_asset`, `Players:CreateHumanoidModelFromDescription`, high-res classic clothing, real UGC hair & accessories, real faces, real rooms/cities/buildings/props), virus-stripped, properly scaled, and lit with `LightingStyle = Realistic`.
>
> **Standing Cast Rule:** **All female characters strictly use the classic R6 boxy body** (`NEVER women_curvy_2`), dressed with unique high-resolution classic clothing, unique UGC hair meshes, and unique accessories.

---

## PART A — 100 Character Design & Diversity Notes (Roblox Catalog + R6)

### 1. Body Rig, Proportions & Silhouette Standards (1–10)
1. **Always spawn R6 rigs from `HumanoidDescription` / Catalog prefabs** — use `Players:CreateHumanoidModelFromDescription` with `Enum.HumanoidRigType.R6` or verified R6 catalog rigs instead of stacking box `Part`s.
2. **Strict classic R6 body for every female character** — keep classic boxy R6 torso/arms/legs on `Sam`, `Nora`, `Mia`, `Mom`, and every female extra (zero `women_curvy_2` or curvy R15 bundles).
3. **Classic rounded R6 head mesh (`SpecialMesh.Head`, scale `1.25×`)** — gives clean Roblox silhouette curvature for smooth lighting and crisp face decal projection.
4. **Boy vs girl visual read via hair, lashes/face & outfits — not weird body swaps** — differentiate characters cleanly at thumbnail size through hairstyle silhouette, face style, palette, and catalog clothing.
5. **Child / toddler height presets (`0.66×`–`0.78×` scale)** — scale baby siblings, toddlers, and little kids cleanly with slightly oversized head ratio (`1.12×` relative) for instant cute readability.
6. **Tall bully / dad / boss height presets (`1.12×`–`1.28×` scale)** — give authority figures and bullies intimidating vertical presence next to a `1.0×` teen protagonist.
7. **Supernatural / giant anomaly scale (`2.5×`–`6.0×` scale)** — reserve colossal rigs exclusively for premise bosses, monsters, and giant gag reveals so scale contrast pops on frame 1.
8. **Elder posture adjustment** — give grandparents subtle forward upper-torso pitch (`4–7°`) plus cane/cardigan/silver-hair props so age reads instantly even from far wide shots.
9. **Exact foot-to-floor grounding (`Y = surface + leg_bottom`)** — calculate exact hip height offset per scaled rig so sneakers never float above tiles or sink into grass.
10. **Zero floating or sunken `Accessory` attachments** — verify `AccessoryWeld` / `Attachment` alignment on every scaled rig so hats, glasses, and backpacks sit flush on heads and backs.

### 2. Real Catalog Hair Meshes & Hairstyle Diversity (11–20)
11. **Ban primitive block-Part hair permanently** — every single named character and foreground extra wears a real sculpted Roblox Catalog / Marketplace UGC `HairAccessory` mesh with proper texture maps.
12. **Protagonist messy layered textured hair** — pick fluffy layered mid-length UGC hair with distinct silhouette spikes/locks (never flat helmet shapes) so the MC stands out from any angle.
13. **Anime spiky / swept rival hair** — give bullies, rivals, and action archetypes sharp swept or edgy parted UGC hair with dramatic side volume.
14. **True Black / Afro-textured hair diversity** — actively stock Catalog afros, short fades, waves, locs/dreads, two-strand twists, and high-top curls across the main cast and extras.
15. **Braids, box braids, cornrows & beaded styles** — rotate braided hairstyles across female and male classmates instead of defaulting every character to straight hair.
16. **Rich female hairstyle variety (zero hair clones)** — mix long layered waves, sleek high ponytails, messy space buns, side braids, twin-tails, shoulder bobs, wolf cuts, and curly puffs across girls.
17. **Adult / parent / teacher hair realism** — use classic side-parts, slick-backs, neat bobs, claw-clip updos, receding cuts, and low buns so adults look visibly older than students.
18. **Grey, silver, salt-and-pepper & white elder hair** — pair authentic elder hair colors/styles with matching eyebrows/glasses on grandparents and veteran principals.
19. **Two-tone, pastel & dyed streaks for standout teens** — reserve split-dye, pink/lavender/cyan tips, or platinum highlights for crushes, skaters, alt friends, or anime-power characters.
20. **Hard forehead-and-eye clearance check** — preview every hair mesh in a close-up front shot; reject or adjust any bangs dipping over eyes, eyebrows, or top half of the face decal!

### 3. Skin Tone & Facial Heritage Diversity (21–30)
21. **Full natural skin-tone spectrum library** — maintain calibrated hex palettes across `porcelain`, `ivory`, `peach`, `warm beige`, `light olive`, `golden tan`, `honey`, `caramel`, `warm brown`, `rich espresso`, and `deep ebony`.
22. **Zero same-skin-tone friend clones** — ensure any 3–5 person hero group spans distinct realistic skin tones and facial/hair silhouettes reflecting real diverse Roblox roleplay casts.
23. **Crowd skin-tone distribution** — randomize town/school extra pools evenly across all skin tones so crowds never look like copy-pasted triplets.
24. **Exact head-torso-arm-leg skin color matching** — lock `HeadColor3`, `LeftArmColor3`, `RightArmColor3`, and visible collar/leg skin regions to the exact same `Color3` (zero grey head / tan hand mismatch).
25. **Consistent shirt-to-skin neck transition** — verify classic shirts with open collars/V-necks/short sleeves reveal matching skin properly via transparent texture pixels (not painted fake white skin).
26. **Freckles, dimples, moles & subtle facial detail overlays** — add crisp optional face overlay decals (freckles, tiny bandaid on nose, light cheek blush, dimple lines) for extra personality on close-ups.
27. **Distinct scar, vitiligo & character-mark representation** — include subtle eyebrow slits, cheek scars, or natural patches on select fighters/mentors/extras for unforgettable storytelling depth.
28. **Supernatural skin tints ONLY when plot demands** — restrict blue (frozen), grey-pale (ghost/shock), neon green (alien/sick), or stone grey (petrified) strictly to active story states and restore normal tones afterward.
29. **Skin-tone lighting contrast check** — test both lightest skin (`>230` luma) against sunny bright walls and deepest skin (`<70` luma) against night sets to verify zero blowout or black-crush.
30. **Distinct eyebrow thickness & color matching hair** — coordinate brow tint (black, espresso, auburn, blonde, grey, dyed) on custom faces so hair and expression never clash awkwardly.

### 4. High-Res Classic 2D Clothing (`Shirt` & `Pants`) (31–40)
31. **Always equip real Catalog `Shirt` + `Pants` templates (`585×559`)** — never paint torsos/legs flat solid `BrickColor` rectangles; real shaded templates give instant folds, seams, and Roblox authenticity.
32. **Prioritize hand-shaded, high-resolution hoodie/jacket folds** — pick shirts with crisp drawstrings, pocket stitching, zipper teeth, ribbed cuffs, collar shading, and subtle ambient occlusion shadows.
33. **Crisp denim, cargo, jogger & pleated-skirt bottoms** — use detailed `Pants` templates with belt loops, knee wrinkles, pockets, seams, hems, or crisp skirt pleats + socks/tights.
34. **Detailed sneakers, boots, loafers & slippers painted cleanly on legs** — ensure every leg bottom features sharp stylized footwear (high-tops, Converse-style canvas, chunky boots, dress shoes, flip-flops).
35. **Reject blurry, JPEG-artifacted, or low-effort copied templates** — inspect every template thumbnail before saving to our wardrobe; toss pixelated uploads and watermarked reposts immediately.
36. **Zero copyrighted brand logos / messy text gibberish** — avoid Nike/Supreme/broken AI text across chests; choose clean iconic Roblox streetwear, stripes, varsity patches, or custom crisp parody graphics.
37. **Clean collar, sleeve & waistband transparency** — verify `Shirt` alpha cutouts match R6 arm/neck seams so there are zero ugly black seams or painted-over mismatched wrist colors.
38. **No UV tearing across arms/legs** — verify `ShirtGraphic` T-shirts don't distort or clip off shoulders; prefer full `Shirt` + `Pants` templates for consistent wrap on all 6 faces of R6 limbs.
39. **Complete seasonal & situational wardrobe packs** — maintain separate Catalog outfits per character for: `casual_day`, `school_uniform`, `gym_pe`, `sleep_pajamas`, `rain_coat`, `winter_puffer`, `formal_prom_suit`, `swim_pool`, and `hospital_gown`.
40. **Instant runtime outfit-swap folder (`ServerStorage/Wardrobe`)** — store curated `Shirt`/`Pants` asset IDs by character & occasion so time-skips, makeover scenes, and weather shifts swap clothes in 1 line of Luau!

### 5. Distinct Archetype Wardrobes & Zero Duplicate Girls (41–50)
41. **Unique outfit for EVERY female character (common-sense rule)** — classic R6 body is shared, but every girl (`Sam`, `Nora`, `Mia`, extras) gets completely distinct clothing style, color story, shoes, hair, and accessories!
42. **MC signature hero look** — lock 1 crisp recognizable color palette & silhouette (e.g., cobalt zip-hoodie over white tee, dark charcoal joggers, crisp white/blue sneakers) across recurring stories.
43. **Crush / co-star feminine style** — give the crush a memorable warm pastel/cream/rose aesthetic (cropped cardigan, pleated skirt, knee socks, Mary Janes or canvas shoes, signature bow/clip) distinct from every extra.
44. **Best-friend comic contrast look** — pick an energetic opposite color to the MC (warm mustard/amber/orange hoodie or overalls, funky patterned tee, chunky sneakers, headphones/beanie) so two-shots pop instantly!
45. **Bully / rival aggressive streetwear** — crimson, black, or forest letterman/varsity jacket, layered chain, ripped dark denim, backward cap or spiky hair, bold boots/high-tops.
46. **Tech / nerd / gamer archetype** — crisp plaid overshirt or graphic zip, dark chinos, stylish thin glasses, wrist smartwatch, optional neck headset or backpack.
47. **Athlete / jock / cheer archetype** — clean jersey or track jacket, athletic shorts/joggers, sweatband/headband, striped tube socks, bright running shoes.
48. **Rich / popular / snob archetype** — tailored camel coat/blazer, crisp turtleneck, gold/silver watch, pleated trousers or tweed skirt, polished loafers, designer-style sunglasses.
49. **School staff & parent realism packs** — mom (cozy cardigan, blouse, jeans/midi skirt, flats), dad (polo/flannel/blazer, khakis, belt, loafers), teacher (knit vest, tie, glasses, lanyard), principal (full dark suit, crisp shirt, red tie).
50. **Uniform & service-job packs** — keep ready Catalog outfits for `police`, `paramedic`, `doctor_scrubs`, `chef_apron`, `barista`, `pilot`, `firefighter`, `prisoner`, `construction`, `janitor`, and `referee`.

### 6. Real UGC 3D Accessories & Props (51–60)
51. **Equip real 3D Catalog `Accessory` meshes — never crude brick attachments** — add dimensionality (hats, hair, bags, glasses, headphones) so R6 characters look straight out of top 2026 Roblox Shorts!
52. **Student backpacks, totes & crossbody bags** — strap classic canvas backpacks, mini leather bags, or duffel bags to student backs for instant lived-in school storytelling.
53. **Hats & headwear variety** — stock baseball caps, backward caps, knit beanies, bucket hats, fedoras, chef toques, crowns, graduation caps, pilot hats, and viral rainbow propeller caps.
54. **Eyewear personality pack** — round wireframe glasses, thick black nerd frames, heart sunglasses, aviator shades, visor goggles, and cracked-lens comedic knockout glasses.
55. **Neck & collar accessories** — over-ear DJ headphones around neck, cozy knit scarves, silver/gold chains, bowties, school lanyards, whistles, chokers, and medical stethoscopes.
56. **Hair ornaments for instant female & character charm** — satin ribbons, butterfly clips, daisy/hibiscus flowers, star pins, scrunchies, pearl headbands, cat ears, and devil/halo motifs.
57. **Waist & hip utility gear** — fanny packs, tool belts, aprons, keys, waist-tied plaid flannels, holstered flashlights, or fantasy spellbooks/belts.
58. **Shoulder pets & cute sidekick props** — tiny parrot, hamster, cat, mini ghost, drone, or floating slime perched on shoulders for mascot stories and humor.
59. **Fantasy / anime transformation accessories** — glowing angelic/demon wings, flowing capes, cyan/gold halos, glowing katana scabbards, and hovering crown/aura rings stored separately for climax beats.
60. **Hard `1–3` accessory ceiling on extras** — cap background extras at max 2–3 cohesive accessories (no neon unicorn-wings + lava-crown + samurai-sword clutter) so scenes stay cinematic and focused!

### 7. Crisp Catalog Faces, Dynamic Expressions & Meme Packs (61–70)
61. **Minimum `512–1024px` anti-aliased face decal resolution** — reject blurry low-res Roblox thumbnails; every face must stay razor-sharp even in tight extreme close-up (`xclose`) shots.
62. **Standard 16-expression core swap pack** — pre-upload & cache `neutral`, `happy_crescent`, `grin`, `smug`, `shock`, `scared`, `worried`, `angry`, `furious_teeth`, `cry_stream`, `sob`, `blushing`, `love_hearts`, `sus_sideeye`, `deadpan_tt`, and `ko_xx`.
63. **Dedicated meme / freaky / comedy reaction pack** — wire the user's upscaled freaky/funny faces into `ReplicatedStorage/Faces/Meme` for instant comedic zoom-ins and punchlines!
64. **Hyper-expressive anime eye overrides** — include `star_eyes` (gold excitement), `money_eyes` (`$$$`), `fire_eyes` (rage/determination), `heart_eyes` (crush), `galaxy_eyes` (OP power), and `red_glow_eyes` (menace).
65. **Dialogue mouth-sync cycler** — flip face decals smoothly (`talk_closed → talk_mid → talk_open`) synced to spoken dialogue amplitude so characters actually *act* when speaking quoted lines!
66. **Automatic micro-blink layer (`every 2.5–4.2s`)** — inject quick 2–3 frame `blink` swaps randomized per actor during holds so nobody stares like a frozen plastic mannequin.
67. **Directional eye-dart / side-eye decals** — keep `look_left`, `look_right`, `look_up`, `look_down`, and `side_eye` variants so characters visually react to speakers, phones, or lurking monsters.
68. **Desaturated "soul left body" shock face** — include a ghostly pale-white hollow-eyed expression variant for total embarrassment, betrayal, or heartbreak gags.
69. **Anchored 2D anime forehead/head FX billboards** — spawn crisp popping `BillboardGui` icons (`💢` anger vein, `!`, `?`, sweat drop, floating pink hearts, cyan waterfall tears, bulb idea, skull) attached beside `Head`.
70. **Calibrated face UV centering (`eyes y=42%`, `mouth y=68%`)** — verify every decal sits centered between hairline and chin with zero mouth clipping into torso collars.

### 8. Recurring Cast Bible, Contrast & Crowd Diversity (71–80)
71. **Permanent `ServerStorage/CastLibrary` folder** — build and save our core cast (`Kai`, `Sam`, `Nora`, `Mia`, `Leo`, `Ash`, `Mom`, `Dad`, `Principal`, `Bully`) once using verified Catalog assets and reuse them across episodes!
72. **Black-silhouette recognition test** — turn every hero temporarily solid black in Studio; confirm you can still tell `Kai`, `Sam`, `Ash`, `Leo`, and `Mom` apart purely by hair + height + accessory outline!
73. **Hero group complementary color triad** — assign each main cast member a locked dominant hue (`MC` blue, `Best Friend` amber/yellow, `Crush` cream/rose, `Rival` crimson/black, `Sidekick` mint/lavender).
74. **Zero duplicate hair meshes across the core 10 cast** — every primary character owns a unique UGC hair ID so viewers never confuse two characters in fast `1.2s` cuts.
75. **Pre-dressed pool of `24–36` diverse town/school NPCs** — build an instant crowd library spanning varied ages, skin tones, genders, hair textures, outfits, and jobs (students, parents, cops, cashiers, joggers, seniors).
76. **No twin-cloning inside the same camera frame** — crowd spawner tracks used hair+shirt combos and forbids identical outfits/hairs appearing side-by-side in one shot.
77. **Pre-built story-state rig clones** — store ready state variants (`_wet`, `_soot`, `_cake_splat`, `_stone`, `_ghost`, `_powered`, `_injured_bandaid`, `_sleeping_pj`) for instant mid-story cut-swaps!
78. **Never reuse a named villain as a background shopper** — reserve core antagonist assets strictly for antagonist scenes so viewers don't get confused on continuity.
79. **Emotional archetype matching** — align wardrobe energy with personality (warm cozy colors for kind characters, sharp dark high-contrast accents for bullies/villains, playful bright colors for comic relief).
80. **Single source-of-truth `CastManifest.json`** — record every character's exact `Shirt`, `Pants`, `Hair`, `Accessories`, `FacePack`, `SkinHex`, `Scale`, and `Role` IDs in JSON so any new Studio place auto-spawns the exact cast in 1 script!

### 9. Catalog Verification, Safety & Asset Hygiene (81–90)
81. **Zero invented or hallucinated asset IDs** — always discover live IDs via `search_asset` / verified Catalog lookups and inspect `thumbnailUrl` or Studio render before locking them into `CastManifest.json`.
82. **Auto-strip embedded scripts from imported rigs/accessories** — immediately destroy any unexpected `Script`, `LocalScript`, or `ModuleScript` hiding inside Creator Store character/accessory models to prevent backdoors/lag!
83. **Verify zero `"Content Deleted"` / grey checkerboard items** — inspect every inserted avatar in Studio Edit mode + check `get_console_output` for failed `rbxassetid://` loads before recording a single frame.
84. **Verify `MeshPart` textures actually render (not pure white/grey)** — catch broken `TextureID` or `SurfaceAppearance` assets immediately during the cast preview screenshot.
85. **Keep R6 `Head` + classic clothing UV compatibility intact** — avoid mixing mismatched R15-only layered bodies onto R6 classic rigs where seams break or float awkwardly.
86. **Strict PG-13 advertiser-safe clothing screen** — skip NSFW graphics, offensive slogans, blood-gore shockwear, or banned symbols so Shorts keep full monetization and global Kids/Teen feed reach.
87. **Zero invisible-head / headless / giant-meme-blob glitches** — keep normal legible human proportions unless the script literally calls for a cursed/invisible head gag.
88. **Avoid heavy particle-spam UGC accessories on extras** — sparkling/fire UGC auras ruin lighting exposure and drop FPS; trigger story VFX intentionally via `ReplicatedStorage/VFX` instead!
89. **Lightweight triangle & texture discipline** — keep crowd NPC accessory counts modest so `15–25` actors on screen still render at smooth `45–60 fps` on Intel UHD Graphics!
90. **Backup local fallback manifest for deleted Catalog items** — keep 1 pre-verified backup `Shirt`/`Pants`/`Hair` ID per core archetype so a random Marketplace takedown never stalls daily uploads.

### 10. Readability, Acting Staging & Camera Polish (91–100)
91. **Clean `Motor6D` rigging for fluid snappy animation** — ensure `Torso`, `Head`, `Left/Right Arm`, and `Left/Right Leg` animate strictly via `Motor6D` `C0/Transform` (never fighting `Anchored=true` limbs!).
92. **Subtle grounded contact shadow disc beneath every foot** — prevents characters from ever looking floaty on bright sunny concrete, grass, or polished hallway tiles.
93. **Rim-light separation for dark outfits/hair** — automatically trigger a cool/tinted backlight behind dark hoodies, obsidian cloaks, or black hair in night/indoor scenes so silhouettes never melt into walls.
94. **Torso-vs-wall color contrast check** — forbid placing a blue-hoodie MC flat against a blue locker wall or dark villain against a black wall (`|ΔH| >= 50°` or `|ΔL| >= 30`).
95. **No pure-black shadow crush on skin or faces** — keep a soft ambient fill or tiny `0.06–0.10` dark-scene head luminance lift so eyes and mouths read clearly even in horror/cathedral beats.
96. **Pre-action face swap (`1–2` frames early)** — flip expression decal `~0.03–0.05s` *before* limbs shoot up or recoil for lively Disney/Moon-Animator snap!
97. **Group / crowd reaction sync** — when a twist or slap hits, drive background NPCs to swap simultaneously to `shock`, `laugh`, or `angry` (with `2–4` frame stagger!) instead of standing frozen smiling.
98. **Clean eye-line & zero hand-blocking close-ups** — adjust raised waving arms, giant props, and hair fringes so faces stay `100%` unobstructed during emotional beats and spoken lines.
99. **Dynamic secondary sway on extras (capes, ponytails, plush props, dog tails)** — add subtle lagged spring motion on attachments so held shots never look stiff.
100. **Mandatory `screen_capture` lineup audit before recording** — spawn all named characters side-by-side in neutral bright light once per new episode and visually inspect every hair, face, outfit, shoe, height, and classic R6 female body before hitting record!

---

## PART B — 100 Building, Room, City & Set Setup Notes (Creator Store + Studio)

### 1. Creator Store Sourcing, Validation & Virus Hygiene (1–10)
1. **Always pull detailed Creator Store / Marketplace models (`search_asset` + `insert_asset`)** — never construct houses, rooms, trees, cars, or cities out of raw boxy `Part` primitives!
2. **Search smart with targeted roleplay keywords** — query terms like `"detailed suburban house"`, `"bloxburg modern living room"`, `"high school hallway interior"`, `"city street pack"`, `"pastel bakery interior"`, `"modern classroom"`, `"hospital lobby"`, `"convenience store interior"`.
3. **Prefer verified, high-detail stylized-realistic packs** — pick cohesive Roblox roleplay aesthetics (Berry Avenue / Brookhaven / Greenville / realistic-stylized low-lag builds) over ancient 2012 stud-plastic free models or hyper-gritty mismatched scans.
4. **Compare `thumbnailUrl` visually before bulk insertion** — pick the cleanest, richest, brightest model matching our story's palette instead of blindly accepting result #1.
5. **Mandatory virus/backdoor script strip on EVERY insert** — immediately scan inserted descendants and destroy unauthorized `Script`, `LocalScript`, `ModuleScript`, `LoadAsset`, `getfenv`, or `require(...)` loaders!
6. **Delete free-model junk & watermarks** — purge leftover creator credit signs, floating `"LIKE & FAV"` billboards, donation pads, welcome GUIs, invisible teleporters, and stray mannequin dummies.
7. **Scale-check every building & room against an R6 dummy (`5.0` studs tall)** — verify doorways are `7.5–9.0` studs tall, counters `3.2–3.8` studs, chairs `1.6–1.9` seat height, and ceilings `11–16` studs for vertical `9:16` camera breathing room.
8. **Organize cleanly under `Workspace.Sets.<SetName>`** — keep every location isolated (`+500` studs apart on X/Z) so sets never overlap, leak lighting, or pop in behind unrelated windows!
9. **Anchor scenery properly & disable unnecessary collisions** — `Anchored = true` on all static architecture/clutter, `CanCollide = false` on tiny decorative props/foliage so cameras and rigs never snag.
10. **Keep scene draw calls Intel-UHD-friendly (`45–60 fps`)** — turn `CastShadow = false` on tiny distant clutter, switch scenery `CollisionFidelity = Box`, and hide inactive distant sets (`Parent = ServerStorage`) while recording another location!

### 2. Modular City, Streets & Exterior Worldbuilding (11–20)
11. **Complete suburban road-and-block pack** — asphalt roads with painted lane dashes, crisp sidewalks, lowered curbs, zebra crosswalks, drainage grates, streetlights, fire hydrants, and speed-limit signs.
12. **Diverse residential neighborhood houses** — mix 2-story craftsman, pastel modern, colonial, cottage, and garage-front homes with pitched shingled roofs, porches, railings, shutters, chimneys, and driveway concrete!
13. **Downtown commercial main street** — row of distinct storefronts (coffee shop, bakery, pizza diner, pharmacy, barber, arcade, cinema, bank, clothing boutique) with striped awnings, patio tables, and glowing signs.
14. **Distant skyline & horizon backdrop ring (`120–350` studs)** — wrap every outdoor town/city with mid-rise buildings, distant hills, stylized mountains, billboards, and clouds so NO angle ever reveals an empty horizon edge!
15. **Lush sculpted landscaping (zero sphere-on-stick trees)** — insert varied Creator Store maple, oak, pine, palm, cherry-blossom, cypress, hedge rows, flower beds, ferns, and trimmed lawn edging.
16. **Clean picket fences, stone paths, mailboxes & yard props** — dress front yards with mailboxes, trash bins, welcome mats, solar path lights, garden chairs, stepping stones, and basketball hoops.
17. **Rich water environments (pools, fountains, rivers, beaches, floating islands)** — use Creator Store pool decks/diving boards/ladders/floaties plus Roblox `Terrain` Water or glossy animated transparent glass water with foam rims and splash emitters.
18. **Back alleys, rooftops & fire escapes** — keep gritty-but-clean urban alley sets (dumpsters, brick walls, crates, AC units, ladders, chain-link fences, warm neon sign spill) for chase, secret, and dramatic beats.
19. **Full school campus exterior** — brick/modern high-school facade, clock/arch entrance, flagpole, bike racks, wide stone steps, bus drop-off lane, benches, sports banners, and lawn trees.
20. **Highway, bridge, gas station & bus-stop transit kit** — modular straight/curved road segments, overhead highway gantries, convenience-store gas pumps, glowing canopies, and glass bus shelters for departure/abandonment/travel hooks!

### 3. Hero Home Interior Sets (21–30)
21. **Cozy Teen MC Bedroom** — real bed frame with layered pillows & rumpled duvet, nightstand + lamp + alarm clock, gaming desk with dual monitors + RGB LED strip + rolling chair, dresser, closet doors, rug, wall posters, window blinds, and string lights.
22. **Modern Family Living Room** — sectional sofa with throw pillows, wood coffee table (snacks, cups, remote), mounted TV wall console, warm rug, fireplace/shelving, floor lamp, tall potted plant, framed art, and hallway arch.
23. **Bright Family Kitchen** — island counter with barstools, granite/quartz counters, stainless steel fridge, stove/oven + range hood, sink faucet, microwave, upper/lower cabinets with handles, toaster, cutting board, and pendant lamps.
24. **Dining Room** — detailed wooden table, 6 matching cushioned chairs, centerpiece bowl/vase, overhead chandelier/pendant, framed sideboard buffet, curtains, and doorway trim leading to kitchen.
25. **Realistic Clean Bathroom** — subway/marble tile walls, glass shower enclosure + showerhead, vanity mirror + sink + soap pump, towel bars, bathmat, toilet, laundry hamper, and bright vanity sconce lights.
26. **Laundry & Utility Room** — front-load washer/dryer pair with glowing dials, upper cabinets, labeled detergent/softener bottles, folded towels, laundry basket, ironing board, and tiled floor.
27. **Entryway, Hallway & Staircase** — front door with glass sidelights, doormat, coat rack/shoe bench, carpeted runner stairs with wood balusters, framed family photos lining the wall, and ceiling pendants.
28. **Suburban Garage / Basement Workshop** — roll-up ribbed garage door, workbench + pegboard tools, cardboard storage boxes, shelving racks, parked hollow car, concrete oil-stain floor, and overhead tube lights.
29. **Attic / Secret Hideout Room** — angled wood rafters, round dormer window with sunbeams, stacked dusty trunks, old lamps, rugs, corkboard clues, and optional hidden hatch/portal prop.
30. **Luxury Mansion Foyer / Rich-vs-Poor Contrast Set** — double curved marble staircase, crystal chandelier, gold railings, tall arched windows, grand piano, velvet ropes, paired with a cardboard-box / tiny-shack poor contrast room!

### 4. Hero School & Campus Interior Sets (31–40)
31. **High-Detail School Locker Hallway** — rows of real louvered metal lockers with number decals/locks, glossy terrazzo reflection floor, glass trophy case, water fountain, bulletin corkboards, fire alarm, `"EXIT"` sign, and sunlit door at the end.
32. **Full Modern Classroom** — 12–16 grid student desks/chairs, teacher desk + laptop + apple/mug, green chalkboard/whiteboard with **real readable lesson notes**, projector screen, wall clock, alphabet/map posters, backpacks, cubbies, and sunlit windows with exterior trees!
33. **School Cafeteria / Lunchroom** — long folding lunch tables, stainless serving counter + glass sneeze guard, menu overhead board, vending machines, register, plastic food trays, recycle/trash cans, and bright skylight ceiling.
34. **School Gym / Prom / Dance Hall** — varnished hardwood court markings, wall-mounted basketball hoops, retractable bleachers, stage + red curtains, DJ booth, rotating disco ball, spotlights, string lights, and swappable `"PROM"`/`"FIELD DAY"` banner.
35. **Principal's Office** — executive mahogany desk, leather swivel chair, framed diplomas, Venetian blinds, filing cabinets, visitor chairs, bookshelf, desk lamp, and nameplate sign.
36. **School Library** — towering wooden bookshelves packed with colorful varied book spines, reading tables + banker lamps, cozy armchair corner, globe, rolling ladder, and `"QUIET PLEASE"` signage.
37. **Science Lab** — dark slate lab islands, gooseneck sinks, microscopes, rack of glowing glass flasks, periodic table poster, fume hood, skeleton display, and stool rows.
38. **Nurse / Clinic Office** — striped privacy curtain, crinkly-paper exam bed, glass medicine cabinet, eye-chart poster, scale, desk, sink, and ice-pack cooler.
39. **School Rooftop** — weathered concrete deck, tall chain-link safety fence, AC compressor units, stairwell bulkhead door, lunch benches, water tower, and full surrounding town skyline!
40. **School Bus & Locker Room Interiors** — yellow bus rows of vinyl seats, steering wheel, fare box, tinted side windows showing moving town outside; locker room benches, cubbies, team banners, and shower tiles.

### 5. Public, Commercial & High-Concept Fantasy/Sci-Fi Sets (41–50)
41. **Retro Diner / Cafe / Bakery** — checkerboard tile floor, red vinyl booths, chrome barstools, glass pastry/cake display, espresso bar, chalkboard menu, pendant globes, and glowing `"OPEN"` neon window sign.
42. **Supermarket / Convenience Store** — bright aisles packed with colorful cereal/snack/soda shelves, glowing glass beverage coolers, conveyor checkout + scanner + register, shopping baskets/carts, and hanging aisle banners.
43. **Hospital Lobby & Nursery Room** — curved reception desk + glass divider, waiting-room chairs, numbered doors, patient stretcher, glowing `"EMERGENCY"` sign, adoption/nursery room with cribs & hanging mobiles, and ambulance bay outside.
44. **Police Station / Courtroom / Jail Cell** — barred holding cells + bench, booking counter, evidence corkboard with red string, oak judge bench + flags + gavel + witness stand for karma/trial payoffs.
45. **Shopping Mall & Boutique Atrium** — multi-level glass railings, escalators, glowing storefronts, clothing racks, mannequins, center marble fountain, potted palms, food-court tables, and bright arched skylight roof.
46. **Arcade / Carnival / Theme Park** — glowing game cabinets, claw machines, neon carpet, ticket counter, prize shelf, cotton-candy cart, Ferris wheel, carousel, and warm overhead bulb festoons!
47. **Airport Terminal, Airplane Cabin & Cockpit** — curved white fuselage walls, blue carpet aisle, padded window seats + overhead bins, galley curtain, illuminated cockpit instrument panel, dual pilot yokes, and sky/cloud deck outside windows.
48. **Outdoor Stadium & Field Day Arena** — striped green turf, crisp white yard lines, tall stadium bleachers, glowing scoreboard, track lanes, orange cones, goalposts, towering floodlights, and `"FIELD DAY"` gantry banner.
49. **Gothic Neon Cathedral / Boss Throne Room** — towering vaulted stone arches, stained-glass lancets, obsidian pillars, elevated throne dais, glowing purple/cyan neon trim lines, braziers/candles, and sweeping dramatic floor reflections.
50. **Sci-Fi Teleport Hub / Secret Lab** — cylindrical glass teleport pods with glowing floor rings, curved holographic consoles, thick power conduits, illuminated blast doors, steel grating floors, and bold `"BACKUP 19% LOW"` alarm screens!

### 6. Architectural Craft, Materials & Zero Blank Walls (51–60)
51. **Mandatory baseboards, crown molding, doorframes & window casings** — reject flat wall-meets-floor box seams; pick models with true architectural trim depth so rooms photograph like real Roblox builds!
52. **Authentic PBR Roblox materials everywhere** — use `WoodPlanks`, `Cobblestone`, `Brick`, `Plaster`, `Marble`, `Slate`, `Fabric`, `Carpet`, `Glass`, `Metal`, `Asphalt`, `Concrete`, `Grass`, and `Water` (never flat smoothplastic on floors/roads/walls!).
53. **Layered `MaterialVariant` & `SurfaceAppearance` PBR packs** — leverage Creator Store normal/roughness/metalness texture packs for crisp wood grain, tiled marble reflections, woven fabric sofas, and textured brick!
54. **Zero blank colored rectangle "posters"** — EVERY wall frame, corkboard, whiteboard, billboard, and locker front gets a real crisp graphic PNG (`poster`, `painting`, `diploma`, `chart`, `map`, `menu`, `flyer`, `photo`).
55. **Real exterior world visible behind EVERY window & glass door** — place trees, neighboring houses, streetlamps, sky clouds, or city towers right outside windows so shots never stare out into an empty void!
56. **Articulated hinged doors & gates** — separate door leaves cleanly around a `Hinge`/pivot attachment so characters physically push open front doors, locker doors, bedroom doors, and car doors on camera!
57. **Full detailed ceilings for low-angle & `9:16` shots** — include rafters, wood beams, ceiling fans, recessed cans, fluorescent grids, skylights, AC vents, and chandeliers because vertical Shorts ALWAYS show the ceiling!
58. **Tactile floor zone variation** — distinguish adjacent areas immediately with different floor textures/rugs (wood planks → woven living-room rug → tile kitchen → grass yard → cobblestone plaza → asphalt street).
59. **Soft beveled glass, reflections & transparency tuning** — dial `Glass` transparency (`0.35–0.65`) and `Reflectance` (`0.15–0.40`) on storefronts, mirrors, aquarium tanks, windshields, pods, and pool water for glossy Studio specular polish.
60. **Avoid z-fighting & overlapping coplanar decals/parts** — offset rugs, signs, crosswalk stripes, and posters by `>= 0.03–0.06` studs cleanly so textures never flicker during camera pushes!

### 7. Micro Set-Dressing, Interactive Props & Signage (61–70)
61. **Lived-in surface clutter on desks, tables & counters** — laptops, mugs, open books, pencil cups, game controllers, tissues, remotes, fruit bowls, salt/pepper shakers, alarm clocks, phones, and stackable trays from Creator Store.
62. **Hollow transparent-glass vehicles (never opaque brick cars)** — pick Creator Store sedans, SUVs, vans, police cars, ambulances, sports cars, and school buses with real seats, steering wheels, dashboards, tinted glass, headlights, and spinning wheels!
63. **Interactive/story-ready Hero Props folder** — stock crisp detailed versions of: phones, tablets, backpacks, trash cans with hinged lids, treasure chests, briefcases, keys, microphones, levers, keypads, giant candy jars, megaphones, trophies, and wedding cakes.
64. **Crisp readable `SurfaceGui` signage (`PixelsPerStud = 64+`)** — bold high-contrast fonts (`FredokaOne`, `GothamBlack`), thick strokes, zero text clipping, spelling checked! Use real in-world rules/labels (`"DON'T SPLASH"`, `"MATH TEST"`, `"OPEN"`, `"SALE"`, `"DETENTION"`, `"EXIT"`).
65. **Swappable Event Banners** — keep reusable ceiling/wall/gantry banners ready to flip text instantly for `VALENTINE'S DANCE`, `FIELD DAY`, `PROM`, `EXAM WEEK`, `POOL PARTY`, or `GRAND OPENING`.
66. **High-appeal Food & Drink Hero Props** — Creator Store pizza boxes, burgers, fries, nuggets, tacos, sushi, ramen, cupcakes, soda cans, milk cartons, energy drinks, and tiered wedding/birthday cakes that look delicious on close-ups!
67. **Urban & Park realism micro-props** — power poles + sagging wires, fire hydrants, traffic cones, park benches, swings, seesaws, slides, picnic tables, trash cans, bike racks, vending machines, umbrellas, and flower pots.
68. **Pet & Mascot environment props** — cozy dog beds, food/water bowls, scratch posts, kennels, aquariums, plush toys, and puppy pens grounding recurring animal subplots.
69. **Mirror & reflective glass hero props** — vanity mirrors, fitting-room mirrors, and dark reflective shop windows that add cinematic depth and enable dramatic reflection reveal shots!
70. **Quick seasonal overlay layer packs** — toggleable `Halloween` (pumpkins/webs), `Winter` (snow banks/wreaths/icicles), `Spring` (blossoms/petals), and `Summer` (beach umbrellas/pool tubes/palm shades) transforming base sets in 1 click!

### 8. Lighting, Atmosphere & `@PetersGang` Realistic Polish (71–80)
71. **Lock `LightingStyle = Enum.LightingStyle.Realistic` + `PrioritizeLightingQuality = true`** — enables Roblox Studio's crisp Future-grade local shadows, specular highlights, and light bounce matching `@PetersGang`!
72. **Bright high-key sunny daylight preset (`luma 135–165`)** — `ClockTime = 13.8`, `Brightness = 2.5`, `ExposureCompensation = +0.12..+0.20`, cool-bright `Ambient (115, 130, 155)`, `OutdoorAmbient (150, 168, 192)`, `GlobalShadows = true`.
73. **Vibrant readable night preset (zero pitch-black crush!)** — deep indigo-violet `Ambient (68, 78, 132)`, crisp cool moonlight key, `ClockTime = 1.5`, glowing warm house windows, bright streetlamps spilling soft pools onto streets!
74. **Golden-hour / sunset preset** — `ClockTime = 17.6`, warm amber `ColorShift_Top`, magenta-gold `Atmosphere`, long crisp shadows for emotional reunions, finales, and crush confessions!
75. **Gothic neon / cyberpunk preset** — obsidian architecture lit by high-saturation **purple (`#a855f7`) + electric cyan (`#22d3ee`)** dual-complement practical strips and crisp rim lights (`sat ~140–155`).
76. **Storm / crisis overcast preset** — slate-blue desaturation, darker clouds, crisp timed lightning `PointLight` bursts + rain emitter for danger/chase climaxes (never leave sunny sky during disasters!).
77. **Tuned `Atmosphere` & fluffy `Sky`box** — crisp gradient sky with stylized clouds/stars (never empty flat color!); gentle outdoor `Atmosphere.Density = 0.18–0.26`, reduced inside tight interiors so walls never wash foggy.
78. **Controlled `BloomEffect` (`Threshold = 1.45–1.65`, `Intensity = 0.20–0.28`)** — bloom ONLY wraps true neon emissives (`orb`, `scythe`, `pods`, `signs`); white shirts, plaster trim, and faces stay razor crisp with ZERO halo blowout!
79. **Balanced `ColorCorrectionEffect` + subtle `SunRaysEffect`** — `Saturation = +0.16..+0.22`, `Contrast = +0.06..+0.10`, soft `Brightness = +0.02`, subtle outdoor `SunRays (0.06–0.10)` for scroll-stopping Roblox vibrancy without clipping highlights.
80. **Physical practical lights inside real fixtures** — nest `PointLight`/`SpotLight`/`SurfaceLight` cleanly inside desk lamps, ceiling pendants, streetlights, neon signs, TVs, disco balls, open fridges, car headlights, and glowing pods!

### 9. `9:16` Vertical Framing, Depth & Occlusion Engineering (81–90)
81. **Generous room dimensions built for camera clearance** — avoid cramped `8×8` box closets; enlarge key story rooms (`18–28` studs wide, `12–16` studs tall) so cameras move freely with zero wall clipping!
82. **True 3-layer vertical depth in EVERY frame** — always stage **Foreground** (blurred plant, railing, desk corner, shoulder), **Midground** (lit hero cast + action prop), and **Background** (detailed shop/house/window/skyline)!
83. **Tall vertical focal points filling top-half `9:16` space** — position soaring roofs, arches, trees, signs, banners, light poles, chandeliers, or sky anomalies in the upper third so vertical frames never feel empty at top.
84. **Clean `top 18%` HUD headroom & `y = 72–82%` caption floor band** — keep crisp calm sky/ceiling space at top for `ui_cards.py` popups and unobstructed ground/floor at bottom so captions pop cleanly without covering faces!
85. **Pre-verify every `SurfaceGui.Face` orientation** — check `Front` (`-Z`) vs `Back` (`+Z`) on signs/screens/chalkboards in `screen_capture` so NO text ever renders backward or hidden behind the board!
86. **Dedicated `CameraAnchors` folder inside every set** — store tested `Part`/CFrame markers (`Hook`, `Wide`, `TwoShot`, `CloseA`, `CloseB`, `OTS_A`, `OTS_B`, `TopDown`, `Worm`, `Reveal`, `InsertProp`) guaranteeing zero wall-clips on fast `1.0–1.55s` cuts!
87. **Zero pillar, ceiling-fan, or streetlamp lens blockers** — sweep every camera anchor trajectory through Studio geometry (`Raycast`) so no lamp post or doorframe slices across a hero's face mid-dolly!
88. **Complementary hero-to-set lighting & hue zoning** — dress cool-toned rooms (`sky blue`, `mint`, `slate`) with warm practicals/skin tones and keep background brightness calm behind bright foreground actors.
89. **Verify `RotateForCapture` FOV match (`42–43°` landscape ≈ `68.5°` portrait)** — test every room's `Hook` and `Wide` anchors in actual rolled `816×1450` capture framing so neither side edge clips hero shoulders or signs!
90. **Mandatory 180-degree axis markers** — keep character left/right dialogue screen placement consistent across cuts inside each room so fast `@PetersGang`-paced cutting stays effortless to follow.

### 10. Multi-Set Production Library, VFX & Pipeline Automation (91–100)
91. **Reusable `ServerStorage/SetPrefabs` library (`.rbxm` backups)** — clean, virus-strip, relight, and tag each Creator Store set ONCE, then reuse & remix across dozens of Shorts in seconds!
92. **3–8 distinct locations per `100–135s` Short** — never trap viewers in one static room for 60 seconds; chain modular worlds (`bedroom → street → bus → school hallway → classroom → gym`) to sustain fresh visual novelty every `12–20s`!
93. **Seamless `500`-stud world zoning** — place all sets cleanly in isolated coordinates inside one Studio place (pre-lighting matched per set zone!) so cuts teleport between locations instantaneously with zero loading screens.
94. **Dedicated `ReplicatedStorage/VFX` emitter library** — reusable Studio `ParticleEmitter` + `Beam` + `Trail` prefabs: `rain`, `water_splash`, `sparkle`, `hearts`, `confetti`, `cash_rain`, `dust_puff`, `impact_ring`, `lightning_bolt`, `smoke`, `fire`, `anime_aura`, `portal_swirl`, `alarm_strobe`!
95. **Living ambient motion inside every set** — add tiny `RunService` loops for spinning ceiling fans, flickering subtle neon signs, swaying palm/tree tops, drifting clouds, pulsing portal rings, rolling cars on distant roads, and rotating disco balls so held frames breathe!
96. **Clean recording hygiene toggle** — 1-line `PrepareForCapture()` helper hides `SpawnLocation`, `Baseplate` decal grid, `CoreGui`, `TouchGui`, `SelectionBox`, and `CameraAnchors` markers automatically before rolling!
97. **Verified `SetCatalog.json` asset index** — store real Creator Store `assetId`, name, category (`home`, `school`, `city`, `horror`, `scifi`, `pool`, `party`), stud footprint, ceiling height, virus-check status, and `defaultLook` for instant automated assembly.
98. **Environment-matched audio metadata tag per set** — tag every set (`indoor_echo`, `outdoor_breeze`, `pool_splash`, `city_traffic`, `rain_storm`, `arcade_buzz`, `cathedral_reverb`) so `audio_tools/mix.py` automatically drops authentic ambient beds!
99. **Pre-record multi-angle `screen_capture` audit** — inspect 1 snapshot from every `CameraAnchor` (`Hook`, `TwoShot`, `Sign`, `Wide`) via `read_file` to catch missing textures, backwards signs, dark corners, or clipped walls *before* recording!
100. **Never record a final video on an empty `Baseplate` again** — enforce a hard pre-capture checklist: real Creator Store set loaded + viruses stripped + `SurfaceGui` readable + exterior windows dressed + lighting preset active + real Catalog cast (with classic R6 females) verified visually!
