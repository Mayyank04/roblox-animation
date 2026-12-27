# Professional Roblox Animation Direction Bible (500 Unique Notes)

> **Purpose:** Hard-coded autonomous **Director's Brain** so you NEVER have to micromanage camera angles, acting, timing, cuts, lighting beats, VFX, SFX, or edits. Drop a script or idea — the director applies all **500** rules automatically.
> **System Total:** `900` (Catalog/Sets/Realism/Tweaks/2 Worlds/30 Avatars) + **`500` (Animation Direction)** = **`1,400` total unique rules**.

---

## 1. Animation Principles Adapted for Classic R6 Roblox (1–25)
1. **Anticipation before every major beat** — precede jumps, slaps, throws, sprints, and head-turns with a `3–6` frame counter-move so motion reads snappy and alive.
2. **Overshoot & crisp settle** — push raised arms, turns, and bounces `6–10%` past target pose, then ease back to final rest across `3–5` frames.
3. **Simulated squash & stretch on rigid R6** — fake cartoon elasticity through vertical hip drops, forward torso leans, micro-hops, and subtle brief `Z` stretch on rubber-limb gags.
4. **Arc-driven limb trajectories** — sweep arms, heads, weapons, and thrown props along smooth curved arcs rather than robotic straight linear interpolation.
5. **Follow-through after sudden stops** — keep swinging arms, hair attachments, capes, backpacks, and heads drifting `2–4` frames after the torso halts.
6. **Overlapping action timing offsets** — stagger joint arrival (`hips → torso → head → arms → accessories` by `1–2` frames each) so nothing moves like one welded brick.
7. **Snappy `easeOutCubic` arrivals** — accelerate briskly into key storytelling poses and cushion gently into holds so hits punch without stiffness.
8. **Slow-in/out for emotional beats** — reserve `easeInOutSine` strictly for quiet reveals, hugs, sorrow, or romantic gazes.
9. **Fast `easeInExpo` into impacts** — compress wind-up spacing and drop maximum speed directly onto the collision frame of slaps, slams, and falls.
10. **Mix `30 fps` stepped energy with `60 fps` camera butter** — keep character snaps punchy while camera dollies/orbits glide silk-smooth at `60 fps`.
11. **Strong open silhouettes on key poses** — pull limbs clear of the torso outline so every gesture reads instantly even as a solid black shadow.
12. **Single clear focal action per beat** — forbid three background jokes competing simultaneously with the main speaker; subordinate secondary cast motion.
13. **Cartoon exaggeration (+35% energy)** — push torso pitches, surprise recoil, lean angles, and stride swings noticeably beyond real life so tiny phone screens feel vibrant.
14. **Preserve solid R6 volume & weight** — match torso lean, knee bend, and settle speed to object weight (heavy treasure chest vs light paper note!).
15. **Ground center-of-gravity convincingly** — shift hips toward the supporting foot during pauses and lean hips ahead of feet when accelerating into sprints.
16. **Intentional 1-frame snap smears** — allow ultra-fast arm swings (`whip`, `slap`, `sword slash`) to leap dramatically in 1–2 frames for comic impact.
17. **Tensioned moving holds** — never freeze dead at `0.00` velocity during dialogue holds; inject subtle breathing chest-bob, micro head-drift, or shoulder sway.
18. **Key-pose hierarchy discipline** — land unmistakable `Story Key → Breakdown → Cushion Hold` beats instead of noisy aimless flailing.
19. **Crisp contact frames on physical touch** — lock exact hand-to-prop, foot-to-floor, and palm-to-cheek frame contacts with zero floating gaps.
20. **Secondary prop spring lag** — lag plush toys, ponytails, capes, dog tails, propeller caps, and lantern swings behind parent motion.
21. **Contrast fast-to-slow energy pacing** — pair a frantic `8`-frame explosion with a crisp `14`-frame stunned hold so velocity reads twice as dramatic!
22. **Reverse-curve energy recoil** — snap knocked-back characters opposite to impact direction before dropping forward/sideways onto the floor.
23. **Asymmetrical appeal posing** — tilt shoulders, hips, and head in opposing counter-angles (contrapposto) rather than stiff straight-box T-poses.
24. **Purposeful stillness for comedy** — contrast chaotic frantic animation with a `0.4s` dead-still stare for maximum awkward meme laughs!
25. **Conserve momentum across hard cuts** — if an actor exits running fast right, open the next cut mid-stride with matching kinetic speed.

## 2. Autonomous Script-to-Shot Breakdown (26–50)
26. **Auto-slice scripts into `1.0–1.55s` visual shot beats** — cut every fresh clause, reaction, prop mention, or emotional turn automatically.
27. **Action-verb to camera-preset mapping** — `run/chase → follow`, `slap/hit → crash + shake`, `whisper → ECU`, `reveal → crane pull-out`, `fall → high tilt`.
28. **Key-noun to macro-insert mapping** — mentioning a `phone`, `key`, `note`, `clock`, `ring`, `bill`, `test`, `lever`, or `crown` auto-fires a `0.7–1.1s` prop insert!
29. **Quoted-dialogue to `OTS` ping-pong** — alternate over-the-shoulder speaker angles automatically whenever two characters trade back-to-back lines.
30. **Plot-reversal crash-zoom trigger** — fire a fast `6–9` frame push onto stunned eyes whenever `"but"`, `"except"`, `"secret"`, `"wait"`, `"never"`, or `"zero"` lands.
31. **Numeric-fact to diegetic UI card trigger** — auto-pop `hud_alert`, `rank_board`, or floating counter when narration names `$1M`, `99%`, `10,000`, `0`, or `#1`!
32. **Threat-mention low-angle trigger** — drop lens low (`worm` height) tilting upward whenever a monster, bully, boss, giant, or king dominates the beat.
33. **Mystery/suspicion Dutch-angle trigger** — tilt horizon `±7–12°` during creepy hints, lying tells, betrayal suspicions, or unstable chaos.
34. **Emotional-turn lighting cue** — shift set mood automatically (`day → storm` on bad news, `night → golden` on heartwarming payoff!).
35. **Time-skip whip/banner bridge** — pair `"later"`, `"next day"`, or `"3 years later"` with a quick whip-blur or crisp corner title pill (`"NEXT MORNING"`).
36. **Flashback camcorder trigger** — wrap `"yesterday"`, `"last year"`, or `"remember when"` in sepia vignette + blinking `REC` viewfinder overlay.
37. **Rule-explanation 3-vignette auto-montage** — split `"In this world..."` exposition automatically into `3` rapid `1.5s` visual examples across varied victims!
38. **`"Except me!"` solo contrast cut** — cut instantly from wide group winning shot straight to isolated tight MC grimace.
39. **`"Suddenly"` smash-cut acceleration** — kill soft transitions and slam straight onto mid-action disaster with `whoosh + boom`.
40. **Act-1 prop payoff callback** — flag the first unusual object shown in `0–10s` and re-frame it prominently during the final climax!
41. **Earned climax hold budget (`2.0–2.6s`)** — protect ONE dramatic reveal/sacrifice beat per Short with a slightly longer slow-push hold.
42. **Button-gag snap-out** — follow main victory with one tight `1.5s` comedic twist image right before the final question.
43. **Ending comment-poll wide/split frame** — frame choices clearly left/right (`Kai` vs `Sam`, `Option A` vs `B`) directly under `choice_poll_grid`!
44. **Mute-watch visual independence check** — verify every beat conveys its story verb *without* narration or captions visible.
45. **Tension-curve rhythm wave** — map script sentences `1–10` intensity, oscillating `rise → micro-breathe → spike → drop → peak!` to avoid flat fatigue.
46. **Ruthless zero-filler beat trimming** — delete walking-down-hallway transitions unless suspense or gag happens during the walk!
47. **Literal visual metaphors for abstract ideas** — depict `"rich"` as overflowing gold/mansion, `"ignored"` as spotlight dimming off MC, `"trapped"` as literal shadow bars.
48. **Ironic reveal framing delay** — hold reaction face `0.6s` *before* spinning camera around to reveal what horrified them!
49. **Plant clue visually before verbal reveal** — flash the secret clue inside background composition once early so rewatches reward viewers!
50. **Deterministic `shotlist.json` intermediate** — compile every autonomous directing choice into inspectable JSON before baking Studio or Blender keyframes.

## 3. Hook Direction — First `0–5` Seconds (51–75)
51. **Frame-0 full-energy peak action** — start literally mid-splash, mid-slap, mid-fall, or mid-panic (zero calm standing!).
52. **Zero black fade-in or studio bumper** — frame `0` hits `100%` target brightness (`luma >= 90` or glowing neon hero).
53. **Simultaneous `0.00s` voice + SFX launch** — fire hook `whoosh`/`pop`/`boom` + first spoken syllable at exact `t = 0.00s`.
54. **Oversized anomaly prop in frame 1** — tower one `3×–20×` weird object (giant jar, sky eye, crown, teleport pod, dragon shadow) behind the R6 hero.
55. **`3–4` rapid cuts inside `0–5s`** — prove visual tempo immediately (`Hook Hero → Rule Trigger → Consequence → Scale Wide`).
56. **Clear unobstructed hero face at `0.0–1.0s`** — crop tight enough to read shock/grin instantly on mobile feed scroll.
57. **Punishment demonstrated by `t <= 6.0s`** — show an extra failing the world rule visually rather than explaining it verbally.
58. **High-velocity hook camera motion (`mot03 >= 16`)** — open with sweeping crane drop, urgent rush-in, or dynamic low push from frame 1.
59. **Villain/threat introduced by `t <= 8.0s`** — catch the bully, monster, strict parent, or dragon actively doing something unfair/scary.
60. **Complementary hook hero-vs-wall color pop** — ensure MC outfit hue contrasts sharply against the opening background (`|ΔH| >= 50°`).
61. **Instant scale-contrast composition** — place tiny `5`-stud R6 character against massive skyscrapers, ocean, castle keep, or monster silhouette.
62. **Immediate visual mystery question** — open on an impossible sight (baby in roadside basket, floating school bus, red glowing counter above head).
63. **Forward-pulling eye-lines** — aim opening actor's gaze straight into the camera or toward the shocking threat right beside them.
64. **Whip-in entrance momentum** — sweep camera sideways/downward from off-axis onto hero during first `10` frames for electric snap.
65. **Curiosity-gap partial reveal** — partially frame giant threat behind doorway/water surface for `1.2s` before bursting clear!
66. **Cute-meets-chaos juxtaposition** — collide vulnerable adorable element (kid, puppy, cake, crush) directly against danger/absurdity.
67. **Zero-delay spoken character snippet (`<= 10s`)** — snap viewers into the scene with one punchy `2–5`-word dialogue line early.
68. **Legible opening world sign (`0–10s`)** — flash one bold in-world placard (`"NO SPLASH"`, `"FREE"`, `"9999"`, `"EXPELLED"`) anchoring mute viewers.
69. **Ban zero-motion intro walks** — never waste seconds `0–3` on someone opening a door casually or walking down an empty sidewalk.
70. **Visual stakes counter/clock seed** — flash visible timer/rank/heart-bar early if the story involves countdowns or status!
71. **Seamless hook-to-Act-1 beat bridge** — cut straight out of the opening chaos into `"Yesterday..."` or `"Except me!"` with zero lull.
72. **Thumb-stop frame-0 composition audit** — inspect frame `1` scaled to `270×480` as if it were the Shorts cover thumbnail.
73. **Zero awkward opening lip-clip or blinking eyes** — force crisp wide open expressive eyes on exact frames `0–15`!
74. **Background extras already reacting at `0.0s`** — pre-pose bystanders pointing, gasping, or fleeing on frame 1 so the world feels live immediately.
75. **Hook retention promise payoff** — never bait a fake dragon/slap in `0–3s` that never pays off inside the actual story!

## 4. Blocking & Spatial Staging in `9:16` Vertical (76–100)
76. **Vertical triangle blocking** — stack foreground low, midground hero, background tall landmark to exploit full `9:16` height.
77. **Z-depth conversation staging** — cheat actors slightly staggered front-to-back instead of flat side-by-side shoulder walls that clip narrow `9:16` edges!
78. **Height-hierarchy dominance triangles** — place high-status bullies/kings higher up steps/thrones looking down at crouching/seated underdogs.
79. **Consistent 3-layer depth rule** — anchor foreground edge frame (`desk corner`, `plant`, `shoulder`), sharp midground cast, detailed distant background.
80. **Strict `180°` dialogue axis lock** — never cross the invisible line between talking actors unless executing a deliberate reveal orbit!
81. **Screen-left-to-right hero progress** — stage heroes charging toward goals left→right; villains/obstacles block from right→left.
82. **Diagonal movement blocking** — walk/run actors diagonally toward/away from camera for 3× stronger perceived speed and depth.
83. **Aperture frame-within-frame** — shoot tense eavesdrops through door cracks, locker gaps, car windows, or stone archways.
84. **Window-voyager depth staging** — place observing actor silhouettes behind interior glass looking down at street chaos.
85. **Vertical eyes rule-of-thirds (`y = 30–42%`)** — anchor close-up eyes slightly above center so bodies, props, and floor captions breathe below.
86. **YouTube Shorts right-side UI safe margin** — avoid placing critical clues or tiny signs inside the bottom-right `16%` where Like/Comment icons sit!
87. **Top `18%` HUD card headroom** — leave calm sky/ceiling above heads whenever `hud_alert`, `phone_chat`, or `choice_poll_grid` triggers.
88. **Bottom `70–84%` caption floor band** — keep busy hero props and tiny feet slightly above caption zone when possible.
89. **Optimal two-shot spacing (`2.4–3.6` studs)** — close enough for vertical `9:16` tightness without colliding raised arms!
90. **Confrontation nose-to-nose spacing (`1.4–1.9` studs)** — compress rival standoffs for electric tension in tight portrait medium shots.
91. **Semicircle crowd funneling** — curve bystanders inward behind the hero so every face points naturally toward the main conflict.
92. **Foreground obstacle reveal wipe** — slide camera sideways past a pillar/locker/bus uncovering a secret character hidden behind it.
93. **3/4 theater cheat angle** — angle interacting actors `15–25°` open toward the lens so BOTH faces stay readable simultaneously!
94. **Classroom desk-aisle blocking** — seat extras on outer desks while keeping central aisle lane clear for sweeping teacher/hero walks.
95. **Vehicle interior passenger framing** — shoot front-seat actors past headrest/dash framing road action right out the windshield!
96. **Staircase/balcony dual-tier power staging** — shoot up stairs for awe/fear or down balcony for isolation/betrayal.
97. **Mirror-reflection truth reveal** — angle hero so reflection shows the secret expression/curse behind their polite smile!
98. **Clean off-screen entrance/exit vectors** — exit actor cleanly past frame border and delay next cut entrance `4` frames for visual rhythm.
99. **Continuous spatial landmarks across cuts** — keep recognizable tree, locker, sign, or banner visible in reverse corners so viewers stay oriented.
100. **Tight cast clustering inside `9:16` safe cone** — verify wide `4–5` person group shots pull back enough so outer shoulders never clip edge borders.

## 5. Lenses, Shot Sizes & Angle Psychology (101–125)
101. **Extreme Close-Up `ECU` (`FOV 26°`)** — isolate sweating eyes, trembling hand, keypad `9999`, or ring glint on high-tension turns.
102. **Close-Up `CU` (`FOV 30°`)** — tight head+shoulders locking raw facial reaction onto viewer empathy.
103. **Medium Close-Up `MCU` (`FOV 36°`)** — go-to snappy dialogue frame showing both face and upper-arm hand acting.
104. **Medium Shot `MS` (`FOV 42°`)** — waist-up balance showing posture, outfit clues, and held props clearly.
105. **Medium Wide `MWS` (`FOV 50°`)** — knee-up action staging for arguments, waves, slaps, and dance moves.
106. **Wide Shot `WS` (`FOV 58°`)** — full-body + rich surrounding room/street confirming grounded feet and spatial stakes.
107. **Extreme Wide `EWS` (`FOV 66–70°`)** — epic world scale for castle plateaus, floating towns, skyscrapers, and massive crowds.
108. **Over-The-Shoulder `OTS` tension** — soft foreground rival shoulder framing protagonist face cleanly in depth.
109. **Balanced `Two-Shot` duo** — equal horizontal framing for best friends, rivals, or romantic crushes.
110. **Triangle `Three-Shot` conflict** — third wheel centered slightly behind between two foreground rivals!
111. **Heroic/Menacing `Worm's-Eye` (`+20–28°` up)** — towers bosses, dragons, kings, bullies, and powered-up heroes sky-high!
112. **Vulnerable `High Angle` (`-25–35°` down)** — shrinks abandoned kids, trapped heroes, and defeated villains instantly.
113. **God's-Eye `Top-Down` (`-75–85°`)** — iconic vertical read for beds, floor messes, maze chases, and kneeling crowds.
114. **Psychological `Dutch Tilt` (`±8–14°`)** — destabilizes chaos, betrayal, mad laughter, dizziness, and dark villain plans.
115. **First-Person `POV` immersion** — drops camera inside actor eyes inspecting phone text, scary door crack, or towering beast!
116. **Crisp `Profile` standoff** — nose-to-nose silhouettes facing across center frame before a fight or kiss gag.
117. **Low `Chase Follow`** — trailing low beside flying sneakers/wheels amplifying adrenaline speed!
118. **High `Crane Pull-Out`** — swooping up & back to expose the huge hidden trap/crowd/kingdom surrounding a lone hero.
119. **Shallow `Rack-Focus` shift** — blur background softly behind crisp hero face, shifting sharp ONLY onto entering threat!
120. **Telephoto compression panic (`FOV 24–28°`)** — flattens dense rushing crowds/cars directly behind fleeing MC so danger looks inches away!
121. **Wide comedy lens punch (`FOV 72–80°`)** — slight close-up forehead distortion amplifying freaky/shock meme faces!
122. **Dedicated `Insert Macro` (`0.6–1.1s`)** — crisp dead-center close shot on rule text, `"F"` grade, `"$1"`, or lever pull.
123. **Through-Glass surveillance view** — frames character inside bus/car/store window with subtle exterior reflections.
124. **Strict `No-Back-of-Head` rule (`BACK <= 60°`)** — forbid filming the back of a head during emotional lines or face swaps!
125. **Mandatory shot-size ping-pong** — alternate wide↔tight continuously (`WS → CU → Insert → MCU → Worm → Two-Shot`).

## 6. Camera Movement & Motion Curves (126–150)
126. **Continuous gentle `push` (`10–22%`)** — give dialogue shots alive subtle forward energy instead of dead tripod holds.
127. **Dramatic `pull-back` reveal** — creep backward widening frame to expose an absurdly bigger threat/room behind MC.
128. **Snappy `crash-zoom` (`6–9` fr)** — accelerate hard into eyes on shock words, secret reveals, or comedic double-takes.
129. **Smooth `arc orbit` (`20–55°`)** — circle hero/couple smoothly during aura power-ups, dances, or heroic transformations.
130. **Lateral `truck/parallax slide`** — glide horizontally past trees/lockers/desks creating crisp layered 3D depth.
131. **Vertical `pedestal rise/drop`** — reveal tall outfit, towering monster head, or floor clue straight up/down `9:16` frame.
132. **Sweeping `crane/jib` establisher** — descend smoothly off rooftop/skyline down onto street-level MC action.
133. **Kinetic `whip-pan` bridge** — blur-sweep violently sideways linking rapid consecutive gags or twin locations.
134. **Tracking `lead` ahead of runner** — run backward ahead of sprinting hero showing panicked face + chasing threat behind!
135. **Adrenaline `chase trail` behind** — pursue shoulder-close behind fleeing runners or diving scythes/vehicles.
136. **Organic `handheld breath` drift (`0.35 Hz`)** — ultra-soft micro-float warming emotional/sad/tense close-ups.
137. **`Hitstop` freeze + violent micro-shake** — halt character poses `2–4` frames while camera punches hard on contact!
138. **Weight-scaled impact `shake`** — `pop=0.02`, `slap=0.09`, `bodyfall=0.14`, `bus/dragon=0.24` with exponential decay!
139. **Directional recoil camera kick** — punch lens briefly in the exact vector direction of a slap, kick, or explosion!
140. **`easeOutCubic` snappy land** — fast initial whip that settles cleanly onto composition with zero mushy drift.
141. **`easeInOutSine` graceful glide** — soft sweeping cinematic orbits for romantic, royal, or somber shots.
142. **`easeInExpo` slam acceleration** — rush steadily faster right into a hard cut or smash impact!
143. **`Move–Land–Hold` clarity rule** — glide into frame, land cleanly, hold `0.4–0.8s` so mobile eyes register text/expressions!
144. **Impact speed-ramp cheat** — slow-mo `0.25×` anticipation apex jumping instantly to `2×` strike burst!
145. **Zero-velocity ban on hook beat** — ensure camera starts moving on frame `1` (`t = 0.00s`) without waiting to wake up.
146. **Horizon level discipline** — keep `roll = 0°` rock-steady on everyday calm shots so intentional Dutch tilts truly hit hard!
147. **Curved Bezier camera splines** — smooth multi-point turns seamlessly around corners (zero sharp robotic waypoint elbows!).
148. **Vertigo `dolly-zoom` cheat** — push physically forward while widening `FOV` simultaneously on `"everything just changed"` realizations!
149. **Avoid dizzy constant camera spin** — cap continuous yaw orbits at `<= 65°` per shot so kids never lose spatial orientation.
150. **Collision-safe raycasted camera rails** — test every path point against walls, roofs, pillars, and buses before baking frames!

## 7. Editing Rhythm, Cuts & Transitions (151–175)
151. **`J-cut` audio anticipation (`0.12–0.25s`)** — drop incoming speaker's voice or door-slam SFX slightly *before* cutting to the new room!
152. **`L-cut` reaction trail (`0.15–0.30s`)** — hold shot on the shocked listener while the speaker finishes their ruthless sentence.
153. **Invisible `cut-on-action`** — slice directly mid-swing, mid-step, or mid-door-open matching movement energy across angles!
154. **`Match-cut` shape bridge** — swap glowing orb → full moon, pizza → round clock, or circular portal → eyeball!
155. **`Match-cut` velocity vector** — exit falling object downward from Shot A → drop straight into frame top of Shot B!
156. **Whip-blur world transition (`4` fr)** — directional smear linking rapid teleport or town-to-school leaps.
157. **Zoom-punch seamless cut** — push rapidly into dark coat/door → pull cleanly out of new room darkness!
158. **Natural occlusion wipe** — let passing bus, truck, or locker pillar fill `100%` frame briefly to disguise scene jump!
159. **Radial vignette flash bridge** — subtle colored edge pulse (`<= 0.55` peak, NEVER solid blind whiteout/redout!).
160. **Record-scratch freeze gag** — pause peak absurd mid-air frame `0.45s` + desaturate slightly for classic viral punchline!
161. **Rapid `0.5s` triple-insert montage** — bang `key → keypad → lock click` (`0.4–0.6s` each!) building breathless excitement.
162. **Rule-of-Three comedic escalation** — cut `Attempt 1 (small) → Attempt 2 (bigger) → Attempt 3 (total disaster!)` getting `15%` faster each!
163. **Comedy reaction-hold beat (`0.35s`)** — let deadpan face linger a split-second longer right after the absurd reveal hits!
164. **Loud-to-silent smash cut** — leap straight from roaring explosion to silent cricket classroom for instant comedy gold!
165. **Eye-blink blackout cut (`2–4` fr)** — drop fast dark blink frame when hero wakes up in dungeon/hospital/bed.
166. **Split-second rim impact flash (`1–2` fr)** — flash crisp high-contrast highlight frame on lightning strike or knockout punch!
167. **Camcorder `REC` flashback dip** — apply sepia grade + white corner brackets + pulsing red dot whenever stepping into memory.
168. **Soft glow dream-sequence entry** — briefly lift bloom & saturation entering imagination/fantasy-daydream cuts.
169. **Razor hard-stop ending (`0.08s` tail)** — end video abruptly right after final syllable (boosts accidental seamless Shorts loops!).
170. **Zero dead transition frames** — trim leading/trailing blank wall frames before assembling final timeline.
171. **Never cut mid-blink** — shift cut boundary `±2` frames so incoming hero opens eyes sharply on frame 1 of the cut.
172. **Avoid accidental jump-cuts** — move camera `>= 25°` azimuth OR change shot size `>= 1` full step on same-subject cuts!
173. **Dynamic cut-rate wave (`40–58 cpm` vs `24–32 cpm`)** — surge cut speed during action/hooks and relax slightly during heartfelt twists.
174. **Ruthless temporal ellipses** — skip walking out door → down stairs → into car; cut directly from grab-keys → inside car driving!
175. **Beat-accent cut alignment** — land major twist/drop cuts straight onto musical downbeats whenever possible.

## 8. Face Acting, Micro-Expressions & Eye Life (176–200)
176. **`1.8s` max static face hold** — swap micro-expressions continuously so no avatar looks like a dead wax mannequin!
177. **Pre-action expression lead (`-0.05s`)** — flip face `1–2` frames *before* head whips or arms shoot up.
178. **Purposeful eye-dart saccades** — flick eyes toward incoming speakers, buzzing phones, or creeping monsters.
179. **Consistent target eye-line lock** — aim pupils at the actual height of the prop/speaker (never blankly past their ears!).
180. **Asymmetric raised-brow smirk** — convey cocky disbelief instantly via lopsided brow/mouth silhouette.
181. **Staggered organic blinks (`2.5–4.2s`)** — randomize blink seeds per character (`2–3` fr closed) during quiet holds.
182. **Double-blink shock realization** — fire `blink → pause 0.15s → blink → wide eyes!` on disbelief double-takes.
183. **Tiny-pupil terror shrink** — shrink pupils inside huge white eye sockets for instant anime horror dread.
184. **Oversized `^^` crescent laugh** — huge thick joyful eyes + wide `D` open mouth reading clearly at `270×480`.
185. **Clenched-teeth furious rage** — massive teeth-grid mouth + flared angled brows + deep red inner throat.
186. **Sharp `side-eye` suspicion hold** — head angled slightly away, pupils locked dead sideways onto liar!
187. **Deadpan `TT` meme blank stare** — flat horizontal brows + tiny straight mouth killing hype awkwardly!
188. **Ghost-white `"soul left body"` drain** — desaturate avatar head (`sat → 0.05`) on total public embarrassment or heartbreak.
189. **Menacing upper-face anime shadow** — cast dark gradient tint across upper brow leaving lower eyes glowing ominously!
190. **Specialty anime eye overrides** — `star_eyes` (hype), `money_eyes` (greed), `heart_eyes` (crush), `fire_eyes` (battle), `galaxy_eyes` (god-mode)!
191. **`X X` knockout eyes + tongue** — classic instant slapstick KO read on pilot/bully/faint impacts.
192. **Audio-amplitude lip-flap sync** — cycle `talk_closed → talk_mid → talk_open` strictly inside quoted character dialogue!
193. **Closed-lip attentive listening** — keep mouth shut reacting warmly/suspiciously while *others* speak.
194. **Forehead pulsing `💢` anger vein** — pop crisp red anime vein billboard right above irritated bullies/parents/chefs.
195. **Elastic `!` surprise mark pop** — spawn `10`-frame bouncing exclamation beside head on sudden ambush/noise.
196. **Floating `?` confusion icon** — tilt head `12°` paired with popping `?` when character misunderstands a rule!
197. **Sliding blue temple sweat-drop** — animate slow downward slide on nervous lying/awkward silence beats.
198. **Animated cyan waterfall tear jets** — stream comic sideways droplets on ugly-cry and sob beats!
199. **Rising blush + floating pink hearts** — trigger softly around crushes during compliments, dances, or rescues.
200. **Background crowd mood mirroring** — push synced `shock`/`laugh`/`angry` faces onto nearby NPCs simultaneously (never frozen smiles!).

## 9. Upper-Body Acting, Hands & Gestures (201–225)
201. **Eye-leads-head-leads-body hierarchy** — glance first, rotate neck second, pivot torso third, swing arms last!
202. **Wide readable arm separation** — pull gestured elbows away from ribcage (`>= 12°`) avoiding merged boxy silhouettes.
203. **Ban twin mirrored arm poses** — offset left vs right height/rotation by `10–25°` so acting feels human and loose!
204. **Snappy index-point accusation** — fast forward arm thrust + torso lean + recoil hold on `"YOU!"` lines.
205. **Double-hand open explain sweep** — rhythmic alternating outward arcs conveying frustration or hype narration.
206. **Shy fidget behind-back hold** — slight toe-in knees + gentle torso sway + tilted head for crush confessions.
207. **Confident hands-on-hips chest puff** — flared elbows + raised chin defining heroes, moms, and triumphant bullies.
208. **Thoughtful chin-tap strategy pause** — one arm folded across belly, other angled up tapping jaw while glancing upward!
209. **Dramatic palm-to-forehead facepalm** — brief head snap downward + slow exasperated headshake on idiot moves.
210. **Victory double-arm sky throw** — full stretched upward V-pose paired with celebratory hop on win beats!
211. **Defensive panic X-guard** — cross forearms protectively in front of face leaning backwards from incoming hazard.
212. **Classic comedic palm-up shrug** — quick upward shoulder hike + angled forearms + raised brows on `"oops!"` twists.
213. **Heartbreak chest-clutch lean** — draw both arms inward curling upper back slightly on betrayal or abandonment.
214. **Slow sarcastic clap** — deliberate spaced `0.45s` rhythmic claps paired with deadpan villain smirk.
215. **Sneaky tiptoe raised-finger creep** — hunched shoulders, elbows tucked tight, peeking corners sharply.
216. **Menacing slow reach forward** — extended trembling arm looming straight toward lens or trembling victim!
217. **Nervous collar-tug / neck-rub** — awkward one-hand neck scratch paired with sliding sweat-drop on lies.
218. **Directional sign/UI cue gesture** — extend clean arm toward `hud_alert`, `rank_board`, or wall poster drawing eyes directly!
219. **Sassy hair-flip head snap** — sharp diagonal chin toss + subtle accessory bounce for diva/rival girls!
220. **Laid-back lean / hands-behind-head** — relaxed arrogant slouch for cool rebels or smug rich kids.
221. **Two-hand shoulder-shake plea** — rapid opposing push-pull on frantic `"WAKE UP!"` friend beats.
222. **Clear mid-frame prop handoff** — pause `8` frames while both hands meet cleanly on gift/note/key before transfer.
223. **Crisp fist-bump / high-five snap** — impact contact spark + quick recoil bounce cementing squad victory.
224. **Dramatic off-screen pointing cue** — freeze arm sharply aimed right/left directing the next hard cut seamlessly!
225. **Defeated shoulder slump drop** — let head and both arms sink heavily downward across `12` frames on loss beats.

## 10. Locomotion, Weight & Physical Action (226–250)
226. **Snappy everyday walk cycle (`±38°`)** — bouncy double-period vertical bob (`0.12` studs), opposite arm-leg swing, brisk `8–10` fr steps!
227. **Heavy swagger bully walk** — wider shoulder roll, slower heavy planted steps, chin tilted high.
228. **Sneaky cartoon tiptoe** — steep forward crouch, wide slow lifted knees, zero footstep boom!
229. **Joyful bouncy skip** — exaggerated airborne double-hop alternating arms skyward on great news!
230. **High-octane `24°`-lean sprint** — wide `±52°` leg pump, `±68°` sharp arms, `0.22` bounce, `4–5` fr steps!
231. **Panicked windmill flee** — frantic wild overhead arm flails + terrified glance-backs over shoulder!
232. **Skid-stop brake slide** — sharp lean-back heels-first halt spawning dual white dust puffs!
233. **True 4-part jump physics** — deep crouch anticipation → explosive stretch launch → floating apex hang → cushioned squash land!
234. **Athletic obstacle vault** — tuck legs sideways clearing fences, desks, or car hoods in one fluid arc.
235. **Alternating ladder climb** — synced opposite hand-foot rung grabs climbing steadily up vertical Z!
236. **Step-matched stair climbing** — plant sneakers strictly atop individual riser heights (zero diagonal ramp floating!).
237. **Weighty sit-to-stand lean** — shift nose over toes first, push upward smoothly using slight arm swing.
238. **Natural chair sit plop** — align hips cleanly onto exact `seat_z`, bend knees `90°`, drop slight cushion settle.
239. **Comedic banana/ice slip fall** — feet kick violently upward horizontally, pause `3` fr airborne, smack back flat!
240. **Heroic slow-mo dive catch** — stretch full horizontal length lunging beneath falling kid/pet/orb!
241. **Buoyant water swim/tread** — rhythmic bobbing torso + churning circular arm strokes spawning water ripples.
242. **Dramatic kneeling plea drop** — drop squarely onto both knees raising clasped hands upward!
243. **Total collapse faint flop** — stiffen briefly straight, tip smoothly backward like a plank, dust burst!
244. **Heavy object push strain** — deep `35°` braced angle, locked arms, choppy grinding foot shuffles.
245. **Loaded box/tray carry sway** — tilted backward counterbalance offset by tiny side-to-side wobble steps.
246. **Staggered knockback stumble** — uneven wide backwards steps waving arms trying to catch balance.
247. **Snap `180°` double-take spin** — quick hop spin facing rear threat with stunned hair/cape lag!
248. **Cartoon dizzy wobble loop** — rolling head circle + drunken torso figure-8 paired with spiral/bird FX!
249. **High-frequency fear shiver** — tiny rapid `±0.05`-stud jitter vibrating shoulders before monsters or bosses.
250. **Victory knee-slide skid** — drop onto knees coasting `6` studs forward throwing fists high + grass dust!

## 11. Slapstick, Combat & High-Energy Comedy (251–275)
251. **Signature `hitstop` slap** — `5`-fr windup → `2`-fr freeze + white/red rim → violent victim head whip + knockback!
252. **Frying-pan overhead bonk** — giant downward arc, metallic `CLANG`, victim pancakes downward briefly w/ spinning stars!
253. **Helicopter grabbed-spin throw** — spin victim overhead `3` full rotations before hurling across room!
254. **Ballistic prop/actor flight arc** — clean parabolic gravity trajectory + crazy end-over-end tumble spin!
255. **Flying book/tray launch** — snappy arm whip launching school prop cleanly straight into rival's face!
256. **Giant-cake crash gag** — burst straight through frosted tiers, emerging covered in white splat decals!
257. **Trash-can stuff & lid slam** — hinge lid open → heave rival head-first → slam lid shut bouncing twice!
258. **Angry door-slam recoil** — smash door hard enough to rattle frame and blow nearby papers sideways!
259. **Stretchy rubber-limb grab** — extend R6 arm `20–30` studs across cafeteria snagging snack/lever!
260. **Scooby-style pillar chase loop** — crisscross hallway doors/pillars swapping chaser & chased rapidly!
261. **Awkward silence freeze-frame** — dead-still crickets hold right after someone exposes themselves!
262. **`Left → Right → Up` monster reveal** — three sharp neck snaps culminating in huge towering shadow overhead!
263. **Slow dread turn** — glacial `1.2s` turn over shoulder revealing glowing-eyed villain inches away!
264. **Cartoon spit-take gag** — puff cheeks → explosive spray mist particle + flying cup drop!
265. **Wet-floor windmill balance** — frantic `1.0s` arm-circle teetering right on curb edge before splashing!
266. **Dramatic faint catch** — limp fall directly into crush's/friend's stunned clumsy arms!
267. **Shock hat/shoe pop-off** — launch cap/crown straight upward hanging momentarily while head drops underneath!
268. **Radial squad panic scatter** — explode `6+` bystanders outward in opposing frantic sprint vectors!
269. **Anime blink-dash vanish** — pose crouch → puff smoke/cyan streak → reappear instantly behind villain!
270. **Ground shockwave slam** — fist-to-floor impact sending expanding stone-ring wave tossing nearby props!
271. **Iconic 3-point hero landing** — plummet from sky → one fist + one knee planted → dust ring → slow chin rise!
272. **Rising power-charge aura** — hover `0.5` studs, flared arms, trembling torso, rocks lifting upward into glowing swirl!
273. **Weapon slash ribbon arc** — full torso twist swinging glowing blade leaving fading neon crescent trail!
274. **Blocked parry spark shower** — recoil forearms briefly crossing blades spraying bright orange sparks + camera punch!
275. **Poetic karma flop** — bully's own prank/sign/ball bounces straight back knocking them flat into puddle/trash!

## 12. Two-Person, Trio & Crowd Interaction (276–300)
276. **Natural conversational ping-pong** — keep tiny `0.15s` breath/eye shifts between alternating speakers.
277. **Active listening reactions** — listener nods, winces, or widens eyes *during* speaker's juicy clause!
278. **Accurate eye-line height matching** — tall dad/king tilts neck `-15°` down; tiny kid tilts `+20°` upward!
279. **Warm calibrated two-arm hug** — tight torso touch, wrapped alternate arms, subtle comforting sway (`zero` arm clipping!).
280. **Reassuring shoulder pat** — gentle angled reach + `2` crisp downward taps + warm softened smile.
281. **Aggressive collar-grab shake** — pull rival up onto tiptoes towering close inside tense Dutch close-up!
282. **Two-way tug-of-war struggle** — mirrored leaning-back strain fighting over backpack, crown, or last snack!
283. **Secret whisper-in-ear lean** — cup one hand beside cheek leaning tight while rival eyes dart suspiciously!
284. **Staggered group jaw-drop (`0.06s`)** — flip `4–5` lined-up heads into shock wave-style left-to-right!
285. **Domino shock ripple across crowd** — spread reaction outward from epicenter so crowds feel alive, not robotic!
286. **Cheering stadium bounce** — asynchronous jumps, waving hats/arms, flying confetti shower behind winner!
287. **Synchronized royal court kneel** — wave of armored knights dropping smoothly to one knee down the hall!
288. **Chanting protest-sign sea** — rhythmic bobbing signs (`"NO MORE MATH!"`, `"SAVE US!"`) filling wide frame!
289. **Parting panic crowd corridor** — stream running extras outward left & right parting directly around standing MC!
290. **Cramped awkward elevator/locker squeeze** — pack 4 stiff bodies shoulder-to-shoulder trading nervous side-eyes!
291. **Back-to-back squad team-up** — circular slow orbit showcasing heroes locked back-to-back ready for battle!
292. **Gentle romantic slow-dance orbit** — soft spotlight dimming room, swaying joined hands, floating golden dust!
293. **Closing bully encircle** — `3` rivals stepping smoothly inward tightening ring around seated/fallen hero.
294. **Exact hand-to-hand object transfer** — pause both hands touching object midpoint for `6` frames before swapping parent!
295. **Gossiping background duo** — lean heads close behind MC throwing smug glances straight at camera!
296. **Public pointing-and-laughing wall** — wide shot isolating blushing tiny MC against huge laughing crowd!
297. **Authority desk tower** — stand principal/teacher tall over seated tiny student shrinking them instantly!
298. **Crossed-spear gate block** — twin guards snap halberds into X slamming shut inches from runner's nose!
299. **Joyful pet greeting dash** — tiny dog bounds straight across frame jumping enthusiastically against owner's knees!
300. **Dramatic ledge rescue reach** — dangling fingertips clutching stone edge as hero dives flat grabbing wrist just in time!

## 13. Medieval / Fantasy & King-Story Direction (301–325)
301. **Throne-room heroic awe push** — low glide straight down red velvet carpet toward gilded towering throne!
302. **Royal decree scroll unroll** — tight macro crack of wax seal unrolling parchment `"DECREE: NO MAGIC!"`.
303. **Knight sword-dubbing kneel** — gleaming flat blade gently tapping left→right shoulder under stained-glass sunbeam!
304. **Heavy drawbridge drop tension** — trembling iron chains, groaning gears, slamming splash across emerald moat!
305. **Portcullis slam trap** — iron grate rockets downward sealing archway sparking cobblestones!
306. **Royal carriage arrival dust-sweep** — tracking low past galloping white steeds kicking golden road dust!
307. **Slow-mo coronation crown lower** — golden light beam + breathless hold hovering inches above head before setting down!
308. **Scheming advisor shadow cutaway** — sharp cut to whispered smirk tucked half inside dark stone pillar!
309. **Sword unsheathe glint insert** — razor close-up metallic drag + brief bright specular star flare!
310. **Steel duel parry choreography** — `hitstop` sparks + sidestep swirl + heavy shield deflect across courtyard!
311. **Heavy shield-bash stagger** — slam rim straight into opponent knocking armor backward onto cobbles!
312. **Mounted knight gallop tracking** — side-parallel horse run with bouncing helm plume and billowing cape!
313. **Sky-darkening arrow volley arc** — launch crisp curving volley cresting high before thudding into shields!
314. **Trebuchet boulder launch whip** — counterweight drops → arm slings → track spinning flaming rock toward wall!
315. **Arcane wizard staff charge** — raise crystal staff spinning glowing cyan rune circle outward across floorboards!
316. **Levitating spellbook page-flip** — tight orbit around glowing floating tome erupting sparkles!
317. **Alchemist potion reaction burst** — pour vial → fizzing bubble swell → colorful smoke puff transformation!
318. **Dungeon iron-cell slam echo** — perspective looking out *through* rusted bars locking MC inside!
319. **Secret rotating bookcase/stone door** — creeping dust grind revealing warm glowing escape stairwell!
320. **Torch-ignite dark reveal** — strike flint → warm amber bloom expanding dynamically outward unveiling lurking army/monster!
321. **Feast-hall royal toast swoop** — soaring crane glide directly over roast meats, goblets, and cheering nobles!
322. **Sweeping dragon shadow forebode** — cast massive winged silhouette sliding rapidly across sunny market square *before* looking up!
323. **Dragon roar peak-crag reveal** — ultra-low angle towering wings unfurling wide against blood-orange sky!
324. **Dragon fire-breath flood lighting** — torrential orange flame cone turning knights, shields, and roofs blazing amber!
325. **Peasant-to-king cape billow** — billowing royal mantle catching ridge wind looking proudly out over the entire kingdom!

## 14. Prop, Vehicle & Door Interaction Direction (326–350)
326. **Hero-prop establisher cut** — flash clean clear close-up of object *before* actor picks it up!
327. **Wrist-snapped object pickup** — bend torso slightly, touch prop cleanly on contact frame, lift smoothly!
328. **Door handle turn + light spill** — twist knob → push door → flood hallway floor with warm bright room light!
329. **Locker slam chain rattle** — slam door firmly causing neighboring padlock/magnet to jitter slightly!
330. **Phone POV live-typing insert** — over-thumb tight frame watching message type out with blinking cursor!
331. **Dark-room phone glow face-fill** — paint cool blue-white screen bounce across eyes reading shocking text!
332. **Car entry/exit choreography** — pull door wide → duck seated cleanly inside behind clear glass → pull shut!
333. **Tire-screech peel-out departure** — spin rear tires throwing smoke puffs while camera lags behind rushing taillights!
334. **School-bus fold-door drop-off** — flashing amber lights → doors swing open → backpacked students file onto yellow curb!
335. **Keypad tap macro (`9999`)** — punch four snappy finger taps ending on red/green LED beep flash!
336. **Heavy two-hand lever yank** — plant feet wide, lean backward yanking giant red drain lever smoothly down!
337. **Bottle/soda tilt-to-lips gulp** — tip bottle `110°` upward matching head tilt back + animated swallow bob!
338. **Backpack unzip & spill dump** — shake upside-down scattering notebooks, pencils, and apples across tile floor!
339. **Treasure chest creak light-wash** — crack lid slowly spilling golden volumetric glow directly onto amazed eyes!
340. **Heavy trash-bag shoulder heave** — crouch lifting saggy bag with strained upward bounce!
341. **Umbrella pop-open rain shield** — snap open above head as rain streaks deflect dynamically outward!
342. **Dramatic cash scatter toss** — fling bills straight skyward fluttering organically past lens!
343. **`"F"` exam paper desk slam** — glide camera straight down onto crisp red circled **`F`** slamming flat!
344. **Alarm-clock smack silence** — blind outstretched hand rockets down slamming ringing clock flat!
345. **Binoculars / telescope iris mask** — crisp dark twin-circle / keyhole vignette panning slowly across distant secret!
346. **Mirror double-take scare** — casual tooth-brush → sudden reflection grins back differently → violent whip-spin!
347. **Giant-prop pull-back gag** — open tight on normal spoon/cup → zoom back revealing it's `20×` taller than MC!
348. **Floating orb hover pulse** — sinusoidal bob + gentle axial spin radiating pulsing cyan point-light onto walls!
349. **Delayed glass-shatter beat** — spiderweb crack holds `6` frames → explodes outward in sparkling tumbling shards!
350. **Low floor key-slide reveal** — track along shining floorboards following dropped key sliding right toward villain's boot!

## 15. Lighting Shifts, Color Storytelling & Mood Beats (351–375)
351. **Bright high-key comedy baseline** — keep daylight playful scenes crisp (`luma 135–165`), saturated, and effortlessly legible!
352. **Warm golden-hour emotion** — bathe reunions, victories, and crush confessions in lush amber low-angle rays.
353. **Cool slate-blue isolation** — shift betrayal, abandonment, and lonely window shots into soft desaturating blues.
354. **Vibrant readable night indigo** — pair rich deep-blue skies (`#182048`) with glowing warm amber windows and streetlamps!
355. **Dual-complement neon fantasy** — contrast electric purple + cyan rim trims across dark gothic or sci-fi architecture!
356. **Crimson crisis alarm pulse** — sweep subtle pulsing red vignette + overhead siren light on countdown danger!
357. **Spotlight confession dim-down** — drop ambient `45%` leaving one crisp overhead cone framing hero duo cleanly.
358. **Instant storm overcast shift** — darken sky slate-grey the exact frame ominous prophecy or bad news lands!
359. **Timed lightning silhouette flash** — strobe bright blue-white sky `2` frames freezing monster/villain razor-sharp!
360. **Diagonal window sunbeam shaft** — slant volumetric light straight across chosen hero standing in quiet classroom/throne!
361. **Night bed phone-glow contrast** — deep cozy room darkness broken cleanly by crisp screen light across stunned brow!
362. **Flickering warm hearth bounce** — animate subtle organic orange intensity ripple (`±12%`) inside taverns/campfires/forges!
363. **Aura color-bounce tint on skin** — wrap cyan/gold/red point light near raised glowing hands painting cheeks accurately!
364. **Creeping shadow engulfment** — expand looming giant shadow smoothly across sunny pavement ahead of monster arrival!
365. **Heartbreak saturation drain** — bleed frame saturation `-60%` across `15` frames when dream shatters!
366. **Transformation vibrancy pop** — snap `+18%` saturation + soft bloom flare the exact frame OP power awakens!
367. **Matched reverse-angle white balance** — keep cut-A and cut-B skin tones identical when pivoting `180°` in one room!
368. **Backlit doorway silhouette reveal** — blast golden/cyan exterior light behind mysterious entering stranger before lighting face!
369. **Practical lamp click cue** — sync audible switch click with instant warm interior light cone snapping ON!
370. **Split `"two-faced"` villain lighting** — light half face warm kind gold, half cool sinister shadow hinting secret betrayal!
371. **Sunset hair-rim halo** — place warm golden key low behind characters outlining UGC hair curls crisply!
372. **Underwater caustic shimmer** — drape animated cyan wavy ripples across submerged actors and sandbars!
373. **Rainbow warm ending bloom** — lift sky warmth slightly on wholesome victory reunions leaving viewers smiling!
374. **Candlelit close-up warmth** — tight soft flicker illuminating conspiratorial letters or midnight secrets!
375. **Classic 2-frame B&W impact flash** — high-contrast monochrome comic smack frame for legendary knockouts!

## 16. Visual Effects (VFX) Direction & Layering (376–400)
376. **Anime radial speed-lines** — frame outer screen perimeter during high-speed sprints, dives, and sudden twist realizations!
377. **Soft radial edge vignette pulses** — replace opaque full-screen color washes with edge glow keeping faces `100%` readable!
378. **Grounded footstep/land dust puffs** — trigger crisp soft radial puffs under skids, falls, and superhero drops!
379. **Expanding flat shockwave ring** — blast horizontal translucent ring outward across floor on heavy slams/magic!
380. **Bright contact spark showers** — scatter crisp orange/white streaks on swords, slaps, metal clangs, and parries!
381. **Directional water splash + ripples** — erupt droplets upward with concentric expanding surface rings on pool/moat entry!
382. **Multi-layer falling rain streaks** — slanted foreground/background streaks + subtle puddle splash dots + overcast grade!
383. **Organic drifting leaves & petals** — float cherry blossoms, autumn leaves, or magic petals gently across golden winds!
384. **Twinkling gold sparkle bursts** — accent clean upgrades, rich reveals, magical transformations, and cute smiles!
385. **Rising pink heart bursts** — float gentle pulsing hearts beside blushing/crushing/dancing characters!
386. **Celebration confetti & cash rain** — flutter spinning multicolored slips or dollar bills during wins & jackpots!
387. **Puff-of-smoke vanish cloud** — billow white/violet opaque cloud hiding crisp teleport/ninja swaps!
388. **Layered energy beam/laser** — pair blinding thin white core + vibrant wide translucent outer glow cylinder + contact sparks!
389. **Jagged animated lightning bolt** — crisp branching cyan/white segments flashing `3–5` frames straight onto strike point!
390. **Floating arcane runes & embers** — drift glowing glyphs/sparks upward around wizard towers, dungeons, and lava lairs!
391. **Swirling circular portal vortex** — spin dual opposing luminous rings pulling nearby dust specks inward!
392. **Sparing comic impact callouts** — rare crisp pop (`BAM!`, `BONK!`, `DING!`) timed exactly onto slapstick climax!
393. **Dynamic sweat/tear emitter drops** — emit cartoonish blue drops cleanly from temples/eyes during panic or sobbing!
394. **Chimney smoke & cold breath wisps** — lazy curling puffs giving cottages, trains, and snowy mornings tangible air!
395. **Translucent layered dragon fire** — blend white-hot nozzle core → golden flame → deep orange/black trailing smoke!
396. **Subtle chromatic-aberration pop (`1–2` fr)** — split RGB edges `3 px` strictly on colossal bass-drop explosions/glitches!
397. **Vertical teleportation streak wipe** — zip cyan/gold scan lines upward across disappearing character silhouette!
398. **Ghost afterimage motion trails** — leave `2–3` fading translucent pose copies behind super-speed anime dashes!
399. **Soft bokeh fairy-light twinkle** — gently pulse blurred warm orbs in bedroom/prom/garden backgrounds!
400. **Floating debris gravity-lift** — bob pebbles/papers upward around charging heroes telegraphing earth-shaking power!

## 17. Audio-Driven Direction, Foley & Music Choreography (401–425)
401. **Frame-0 punchy hook SFX** — fire crisp `whoosh`/`pop`/`boom` at `0.00s` arresting instant mobile thumb-scroll!
402. **Pre-reveal audio riser swell (`0.6–1.2s`)** — climb pitch/noise tension building seamlessly into giant drop!
403. **Dead-silence music drop (`0.25–0.50s`)** — mute music right before punchline or fatal reveal making voice boom `10×` louder!
404. **Downbeat cut synchronization** — snap montage cuts squarely onto `128 BPM` music kicks/snares for subconscious groove!
405. **Whisper → tight `ECU` lean** — pair soft intimate vocal delivery with ultra-close hush framing!
406. **Shout → recoil pull + camera shake** — explode wide slightly shaking lens on high-volume angry screams!
407. **Cry → slow gentle push + stripped piano** — pull back energetic drums letting emotional melody breathe!
408. **Stereo L/R spatial SFX panning** — pan passing cars, off-screen shouts, and splashes left/right matching visual side!
409. **Layered macro impact recipes** — combine sub-`boom` + mid-`slap`/`thud` + high-`sparkle`/`debris` for full phone-speaker punch!
410. **Material-matched footstep foley** — swap crisp wood, hollow tile, crunch gravel, soft grass, or wet splash by exact surface!
411. **Hinge-matched door creak/slam** — trigger exact creak duration matching slow push or crisp slam on bang!
412. **Doppler siren/horn approach** — rise pitch approaching camera, fall away smoothly passing behind lens!
413. **School bell chatter cut** — ring shrill bell silencing background murmur instantly triggering hallway rush!
414. **Notification ding reaction cue** — fire `sms_ding` `4` frames before character glances swiftly down at phone!
415. **Crowd gasp/laugh swell** — reinforce visual crowd mood mirror with authentic quick layered gasp/cheer!
416. **Heartbeat suspense pulse** — deepen rhythmic thump accelerating smoothly beneath dangerous countdown clocks!
417. **Sword draw metallic ring** — sharp crisp ringing scrape synchronized to glint close-up!
418. **Dragon sub-bass chest rumble** — low rolling vibration paired with soft camera tremble before wing reveal!
419. **Instant acoustic room-tone shift** — flip ambient bed cleanly (`school_yard ↔ quiet_classroom ↔ rain_street ↔ dungeon_drip`) per cut!
420. **Vinyl record-scratch gag** — pair straight with sudden freeze-frame awkward twist!
421. **Accelerating clock-tick urgency** — double tick frequency below `00:05` ramping panic!
422. **Rising harmonic sparkle climb** — ascend chimes pitch matching rising orb/level-up bar!
423. **Relief exhale breath tail** — brief calm sigh landing right after narrowly dodging catastrophe!
424. **Hard ending audio chop (`0.08s` tail)** — kill music & tail cleanly right behind final syllable!
425. **Locked `-9.5 LUFS` true stereo punch** — enforce `STRICT_AUDIO=1` (`[-11.5, -7.0] LUFS`, `TP <= -0.1 dBTP`, `MUSIC_DB = 15`) on every master!

## 18. UI Cards, Captions & Sound-Off Storytelling (426–450)
426. **Elastic pop-in word captions** — bounce `0.76 → 1.07 → 1.0` smoothly across `4–5` normalized `60 fps` frames!
427. **Smart glue-word pairing (`word_plus`)** — fuse ultra-short (`< 0.11s`) `"a/in/to/my"` glue words at `5+ wps` eliminating strobe fatigue!
428. **Restrained keyword color coding** — crisp white base; gold numbers (`999`, `$1M`), red danger (`DEAD`, `STOP`), cyan power (`ORB`, `LASER`).
429. **Unobstructed caption floor band (`y = 70–84%`)** — anchor text cleanly below character chins over calm ground/floor!
430. **Compact single-word clamp (`<= 70%` W)** — auto-shrink mega words smoothly so edges never touch phone bezels!
431. **Zero UI-card vs caption collision** — position `ui_cards` inside top `6–36%` while captions live safely at `70–84%`.
432. **Rule-card Beat 1 pop (`hud_alert`)** — flash premise rule cleanly in `0.2–2.8s` reinforcing audio hook visually!
433. **Live-typing group-chat phone (`phone_chat_card`)** — animate incoming bubbles + typing cursor bar selling modern school drama!
434. **Parody order confirmation (`phone_order_card`)** — instant punchline payoff (`"100 NUGGETS DELIVERED"`)!
435. **Creator/stat card (`yt_channel_card`)** — crisp subscriber/follower climb animation for fame/bet plots!
436. **Tier leaderboard (`rank_board`)** — crisp `S / A / B / C / F` visual drop slamming MC straight onto **`F`** before twist!
437. **Handwritten clue insert (`handwritten_note`)** — ruled paper macro revealing secret address, confession, or warning!
438. **Dynamic set banner (`event_banner`)** — instant themed branding (`"PROM NIGHT"`, `"FIELD DAY"`, `"ROYAL BALL"`)!
439. **Final-3s comment-poll card (`choice_poll_grid`)** — clean `[A]` / `[B]` color-coded options multiplying comment rates `10–15×`!
440. **Urgent countdown pill shift** — tick down `00:10 → 00:00` flipping border gold → pulsing red below `00:05`!
441. **World-integrated `SurfaceGui` proof** — mirror key rules directly onto chalkboards, marquees, posters, and notice boards!
442. **Head-tracked floating numeric counters** — smoothly bob bare clean numbers (`999`, `$0`, `1%`) directly over moving characters!
443. **Subtle arrow/circle clue ping** — brief `0.6s` pulsing highlight strictly on tiny hard-to-spot background twists!
444. **Quick comic bubble for silent extras** — tiny iconic emoji bubble (`😱`, `❤️`, `💀`, `❓`) above background NPCs!
445. **Authentic camcorder `REC` viewfinder** — corner brackets + pulsing dot + date stamp separating past flashbacks immediately!
446. **100% sound-off mute readability** — run visual check ensuring muted viewers grasp rule, twist, and ending!
447. **Pre-cached word-caption RGBA sprites** — render each unique word sprite once, speeding `120s` 2K60 post-encode `~10×`!
448. **Zero-tofu UTF-8/BOM sanitization** — scrub smart quotes, BOMs, zero-width chars, and verify font glyph bboxes automatically!
449. **Twin clean + captioned exports** — archive un-captioned `silent_clean.mp4` alongside finished `out.mp4` for dubs & compilations!
450. **Zero watermark/Studio-chrome guarantee** — crop out all Roblox menu icons, focus rings, and mouse cursors every single frame!

## 19. 25 Genre-Specific Directing Playbooks (451–475)
451. **Forbidden-Rule Survival** — kill/trap an extra by `4s`, keep looming monster silhouette haunting background windows/water!
452. **Crush / Love Triangle** — golden soft backlight, slow eye-darts, rising pink hearts, balanced final `[A vs B]` poll!
453. **Family Abandonment / Tearjerker** — low tiny-kid angle, rain/indigo night, silent heartbreaking pause, warm golden hug payoff!
454. **Bully Karma Comedy** — loud swagger bully early → escalating petty pranks → catastrophic poetic public humiliation!
455. **Anime Power Parody** — dramatic worm-angles, radial speed-lines, glowing eye overrides, teleport/stretch/aura finishers!
456. **Rank / Rich-vs-Poor** — relentless visual contrast (`mansion marble` vs `cardboard shack`, `gold limo` vs `broken bike`) + tier board!
457. **Interactive Puzzle / Challenge** — readable timer pill, sharp macro clue inserts, brief guess beat, shocking twist answer!
458. **Anomaly / Horror Service Job** — bright friendly counter → subtle creepy smile/distortion glitch → flashing red alarm → frantic flee!
459. **Role Reversal (Kids ≠ Parents)** — tiny kid sitting tall on giant throne/desk ordering kneeling confused adults!
460. **Sci-Fi Pod / Glitch Thriller** — glowing cyan cylinders, `BACKUP 19%` HUD, chromatic glitch frames, whip-teleport wipes!
461. **Medieval King Betrayal** — towering throne low-angles, scheming advisor smirk cutaways, crossing guard spears seal trap!
462. **Dragon Siege Spectacle** — overhead shadow sweep → roof quake dust → amber fire-flood sky → heroic wall leap!
463. **Wedding / Event Chaos** — chain `1` escalating slapstick catastrophe every `2.5s` right through cake crash finale!
464. **Body / Emoji Curse** — oversized meme-head silhouette contrast, bathroom mirror horror reveal, absurd everyday inconvenience!
465. **School Exam / Principal Trap** — fast clock ticks, sweating `ECU`, dramatic flying red **`F`** paper, booming office door!
466. **Pet / Mascot Rescue** — warm puppy eye-level lenses, frantic sprint chase through alleys, emotional reunion hug!
467. **Time-Freeze World** — freeze entire crowd greyed mid-air while colored MC strolls freely nudging floating cups/ties!
468. **Shrink / Giant Curse** — giant looming sneaker worm-angle vs towering grass blades + booming muffled giant voices!
469. **Heist / Sneak Mission** — tiptoe lean, moving guard light-cones, keyhole peeks, razor laser dodge arcs!
470. **Sports / Field Day Showdown** — fast side tracking chase, slow-mo photo-finish ribbon tear, erupting stadium confetti!
471. **Fake Friend Exposed** — crisp phone chat screenshot reveal, stunned silence drop, cold turn-away exit!
472. **Hospital / Medical Twist** — clean sterile light, dramatic X-ray/scan insert, stunned doctor jaw-drop!
473. **Travel / Airplane Disaster** — claustrophobic shaking cabin aisle, screaming passenger wave, flying cockpit chaos!
474. **Secret Room / Portal Find** — creeping push behind moved bookshelf revealing dazzling forbidden world spill!
475. **Long-Form `10–15 min` Movie Expansion** — inject mini-cliffhangers every `90s`, rotating subplots across `5+` distinct districts!

## 20. Autonomous Self-Direction, QA & Self-Healing Loop (476–500)
476. **Zero-micromanagement script intake** — accept just a premise or script and auto-generate full `shotlist.json`, cast, mood, SFX, VFX, and UI cards!
477. **Automated sentence tension scoring (`1–10`)** — drive cut rate, FOV tightness, music volume, and shake weight straight from emotional curve!
478. **Shot-preset repetition guard** — track last `3` camera styles blocking lazy repeating angles automatically.
479. **Automatic `Raycast` obstruction auto-fix** — if a lamp, wall, or tree clips a camera anchor, swing azimuth `±18°` or nudge inward automatically before rendering!
480. **Keyword-to-expression auto-binder** — tag dialogue/narration sentiment words (`scared`, `laughed`, `yelled`, `cried`, `smirked`, `shocked`) straight onto face swaps!
481. **Action-to-SFX/VFX auto-injector** — every `slap`, `splash`, `teleport`, `fall`, `door`, `horn`, `flash`, and `reveal` auto-fires synced sound + particles!
482. **Data-driven `ui_cards` auto-generator** — detect quotes, texts, numbers, ranks, countdowns, and ending polls to build crisp PNG cards automatically!
483. **Auto-choreographed crowd mood layer** — flip surrounding extras into synced `shock`/`cheer`/`panic` waves matching main beat intensity!
484. **Zone-matched `SetMood` auto-switcher** — apply exact lighting, sky, window-glow, and room-tone tag instantaneously on location teleports!
485. **Pre-render `frame_0` & `mot03` enforcement** — reject/auto-reframe any opening shot under `luma 90` or `mot03 < 16`!
486. **Mandatory `10s` dress-rehearsal smoke test** — verify new set framing, `transpose=2`, FPS, and audio before committing full `120s` capture!
487. **Pre-record `CameraAnchor` visual sweep** — audit one frame per hub via `screen_capture` catching clipped walls or backward signs!
488. **One-click `verify_oakridge.luau` preflight** — demand `TOTAL_FAILS = 0` (`rogue=0`, grounding, classic-R6 females, text/brand hygiene) before rolling!
489. **Zero-error `frame_qc.py` post gate** — hard fail on flat wall-clips, dark crushes, whiteouts, tofu glyphs, or audio LUFS/TP misses!
490. **Full `1-fps` contact-sheet visual scan** — eyeball the entire finished Short in 10 seconds catching any stray glitch before upload!
491. **Surgical single-beat re-shoot workflow** — re-record ONLY the `2`-second broken beat and splice seamlessly instead of re-rendering all `120s`!
492. **Continuous `@PetersGang` telemetry benchmark** — verify every finished Short meets `1.0–1.55s` cuts, `4.4–5.0 wps`, `<= 0.10s` gaps, `1440×2560 @ 60 fps`, `-9.5 LUFS`!
493. **Automated `script_check.py` title & hook lock** — block `#shorts`, `Part 2`, `What If`, `POV`, morals, `"MC"` literal, or `> 6`-word titles pre-render!
494. **Mandatory sound-off mute comprehension check** — confirm key signs/actions/cards alone tell the entire twist clearly!
495. **Safe dual-export + draft upload lock** — write `out.mp4` + `silent_clean.mp4`, set `categoryId="20"` (`Gaming`), `tags=[]`, Auto-Dub ON, `"status":"draft"`!
496. **Post-capture Studio clean-restore** — switch back to `Edit` mode (`RotateForCapture=false`, `Device=default`, upright camera) automatically after filming!
497. **48-hour retention drop-off diagnosis** — read exact YouTube Studio swipe curve second and fix that exact beat style on the next video!
498. **Hook A/B variant testing** — keep alternate `0–3s` openings ready to test visual curiosity vs action slap hooks across similar tropes!
499. **Weekly winning-preset promotion** — save standout camera moves, gags, lighting moods, and cast reactions directly into reusable library presets!
500. **Golden Autonomous Rule: Show, Don't Ask** — whenever a script lands, pick the best world, cast, lighting, cuts, acting, VFX, SFX, captions, and polls automatically, run all checks to `0` errors, and deliver a finished `2K60` Short ready to watch!
