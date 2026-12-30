---
name: trend-reel-3d-style
description: "Remakes a trending meme reel (TikTok / Reels / Shorts, usually sent as a video link) as a glossy yellow-noob Roblox 3D animation, in the style of the user's approved reels \"Christmas as a kid vs now\" and \"Today's kids vs 90s kids\": 9:16, 20-40 s, no voice-over, only music, sound effects and a big title. Shiny blocky characters with bendy arms and hand-drawn meme faces, lit detailed rooms, one gag per shot, \"then vs now\" mood changes, an added punchline, rendered in Blender with Python and delivered with music and as an SFX-only version for the trending sound. Use whenever the user sends a reel and says \"turn this into Roblox style\", \"do the same for this reel\", \"same style as the last one\", \"trend reel\", \"remake this trend\", \"as a kid vs now\", \"X vs Y kids\", or wants a no-voice Roblox meme reel, even if they don't name this skill. For narrated story reels use story-reel-3d-style instead."
---

# Trend Reel 3D style (Blender)

The user sends a trending reel. You remake it, shot for shot and beat for beat, as an original glossy Roblox-style 3D animation, then improve it with one or two ideas of your own.
Everything is code: Blender's Python module renders the frames, OpenCV/PIL adds the title and effects, numpy and ffmpeg make the sound.

Both approved reels are in `examples/` in full and render out of the box. `engine/starter` is a small working reel (3 shots, 6 s) to build new ones from.

## What the user wants
- 9:16, 1080x1920, 30 fps, usually 20-40 s: the reference's own length.
- **No voice-over.** Music, sound effects and the title only.
- The reference's idea and timing, kept recognisable, plus small creative changes. They say "adjust a bit if you can" and "cook".
- High quality: glossy, bright, colourful, smooth. Never dull, washed-out or laggy.
- Two files: with music, and sound effects only (so they can add the trending sound in the app).
- Ask before spending any paid credits. Neither reel needed any.

## The style in one page
| Part | The look |
|---|---|
| Characters | Shiny yellow plastic noobs: square body, rounded cylinder head, bendy one-piece arms and legs. Kids are 0.72-0.74 scale with a bigger head; adults are 1.0 with stubble and eye bags. Told apart by hats, hair and shirt prints. |
| Faces | Hand-drawn black-line meme faces on the head (wide eyes, drool, dead stare, crying-happy, manic grin). They swap instantly on the beat and carry the joke. |
| World | Real rooms with furniture, posters, plants, rugs and window light. Three or four soft area lights, big soft reflections, strong clean colours. |
| Then vs now | Each side has its own set, light, colour grade and music. The change between them is an event: a colour drain, a white dissolve, a record scratch. |
| Shots | One gag per shot, 1.3-3 s each, hard cuts on the reference's cut times. The camera always drifts or pushes, and shakes on hits. |
| Motion | Snappy cartoon timing: anticipation, overshoot, squash on landing, bouncy settling. Nobody is ever fully still. |
| Title | Two lines, top of frame (centre y=286), Montserrat Black, white with a thick black outline. The second side gets a colour (red or yellow). It pops when it changes. |
| Effects | Glow on near-white parts, light vignette, white flash on hits, speed lines, sparkles, Zzz, hypno rings. One per moment, short. |
| Sound | Every visible action has a sound on its exact frame. Music switches mood with the picture and dips under effects. -14 LUFS. |
| Ending | An extra punchline that brings both sides together. Both reels ended this way and the user liked it. |

More detail and numbers: `references/style.md`.

## Pipeline
Work through these in order. Read `references/lessons.md` before step 3.

1. **Study the reference.** Get the file, then measure it: length, cut times (frame differences), title text and when it changes, the action and face in each shot, and where the music turns. Make a contact sheet and look at every shot. Write a table: `shot | frames | set | who | action beats (s) | face changes | sound`.
2. **Plan the remake.** Keep the cut times so the original trending sound still lines up. Decide the sets (reuse one room for several shots), the cast, the props. Then decide the changes:
   - swap anything unsafe for a young Roblox audience (self-harm, weapons, alcohol) for a cartoon gag with the same rhythm;
   - replace real brands, logos and faces with original designs;
   - add a punchline of 2-4 s after the reference's last shot.
3. **Create the project.**
   ```bash
   bash <skill>/tools/setup.sh <studio>
   ```
   ```bash
   bash <skill>/tools/new_reel.sh <studio> <reel_name>
   ```
   The first is once per machine. Add `christmas` or `kids-vs-90s` as a third argument to start from a finished reel instead of the starter. Run everything below inside `<studio>/<reel_name>`.
4. **Fill in the five files:** `reel.py` (name, length, cuts), `sets.py` (rooms, cast, props), `d.py` (one function per shot), then later `post.py` (titles, effects) and `mix.py` (sound). API in `references/engine.md`.
5. **Storyboard.** Render three stills per shot at a third of the size and look at them:
   ```bash
   bash go.sh work/b board2 3 34 && ../.venv/bin/python sheet.py work/b work/b.jpg 270 6
   ```
   Fix framing, hidden faces, unreadable props. Repeat until every shot reads in one glance without sound.
6. **Motion preview.** All shots, every second frame, small:
   ```bash
   bash prev.sh && ../.venvb/bin/python plan.py
   ```
   `plan.py` lists odd jumps and decides which frames to render. Look at every shot as a strip:
   ```bash
   ../.venv/bin/python strip.py work/pv 0 120 4 10 work/s.jpg 180
   ```
7. **Titles, effects, sound.** Check stills with `post.py still` and build the mixes with `mix.py`:
   ```bash
   ../.venv/bin/python post.py still work/pv work/p 10,60,130 && ../.venv/bin/python mix.py
   ```
8. **One full-quality frame per set** (`bash go.sh work/t 40,130 3 100`). Look at it at full size. This also gives the time per frame: multiply by the `render` count from `plan.py` and tell the user how long it will take.
9. **Final render,** detached, then one background wait for the marker:
   ```bash
   setsid nohup bash chain.sh > work/chain.txt 2>&1 &
   ```
   It is resumable: if it stops, run it again. The marker is `work/chain.done`.
10. **Check and deliver.** `../.venv/bin/python qa.py`, then look at `work/qa.jpg` and at a few full-size frames (title changes, flashes, small glowing or transparent props). Fix only the affected frames, rebuild, check again. Send both MP4s, with the music credit and what you changed from the reference.

## Rules
- Judge quality only from frames you looked at and numbers a tool printed. You cannot hear the mix: say so, and ask the user to listen.
- Stay original: no copied watermarks, brands, real people or game logos. The trending song is usually copyrighted: never put it in the file, give the SFX-only version.
- The bundled music needs a credit in the post: see `references/sound.md`.
- Deliver as soon as it is ready, in one or two plain sentences plus what changed.

## Files
| Path | What it is |
|---|---|
| `references/look.jpg`, `references/faces.jpg` | stills from both reels; every face with its name |
| `references/style.md` | exact numbers: scale, cameras, lights, materials, grades, titles, timing |
| `references/engine.md` | every helper, coordinates, faces, sets, project files, commands |
| `references/lessons.md` | mistakes already made and their fixes |
| `references/sound.md` | sound list by use, music, mixing, credits |
| `references/reels.md` | both reels shot by shot: what each gag is and where its code is |
| `examples/christmas`, `examples/kids-vs-90s` | complete per-reel files; copy any set, prop or shot |
