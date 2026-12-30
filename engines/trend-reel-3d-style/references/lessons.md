# Lessons from the first two reels

## Before building
- Measure the cut times from the video; do not guess them from watching. The trending sound only lines up if the cuts match to the frame.
- Keep the whole reel in a handful of sets. Reusing the same room for "then" and "now" is stronger, not cheaper-looking.
- Swap gags that hurt someone. Keep the rhythm and the sound of the original beat, change what happens.

## Staging faults seen in storyboards
| Fault | Fix |
|---|---|
| Arm or prop covers the face | move the hand target outwards or lower, turn the body 10-25 degrees |
| Prop too small to read | make it 1.5-2 times life size and closer to the camera |
| Empty first frames while a character runs in | start them already at the frame edge or in frame |
| Head cut off by the title | lower the look-at point or widen the fov |
| Reaction too timid | double it; meme timing needs big shapes |
| Second character half out of frame | widen fov by 4-8 and re-centre between them |
| Same objects at the same height cross through each other | separate them in y by at least .4 |

## Things that looked wrong when rendered
- **Pale pink flame.** A bright base colour plus strong emission bleaches. Use a black base and emission near 1 with a saturated colour (`setkit.flame`).
- **Glass highlight that looked like torn paper.** Keep it a thin soft streak at low alpha.
- **Goo that looked like polka dots.** Each splat needs a big blob, two small satellites and a slow drip.
- **Chalk figures without legs, prints with tiny details.** Draw thick and simple: it is seen at phone size.
- **A flying object that jumps when the shot's phase changes** (spring launch, then bonk). Write one path for the whole flight, or make both formulas meet at the same point.
- **Lights visible as white rectangles.** `light()` hides them from the camera; keep that.
- **Flickering surfaces.** Two faces in the same plane: move one by .02 or more.
- **Dull yellow.** Never change the view transform; keep saturation at 1.08-1.10.

## Motion
- Characters that only move their face look dead: add breathing (`osc(t,.45)`), a head sway and a small bob.
- Smoothed in-between frames smear anything that flips, clicks, snaps or repeats quickly. List those ranges in `NATIVE`.
- Alternating camera positions (one-eye trick) must be hard swaps, never blended.

## Post
- Title swap exactly on the cut: compare with the cut time minus a tiny margin, or it is a frame or two late.
- `Error: assert w+2*sw<W-60` means a title line is too wide: lower its size.
- Preview JPG sheets can look duller than the MP4. Judge colour from the encoded video or a PNG.

## Sound
- Quiet effects vanish under music. Read the printed level per second and lift weak passages with `LIFT`.
- Put the sound on the visible hit frame, not on the start of the movement.
- Fade the music out within .02 s at a record-scratch change, so the switch is felt.

## Finishing
- Check every small glowing or transparent prop at full size in the final video. The flame fault was only found there.
- A small colour fault can be repaired on the finished frames, but limit the area strictly and look at every camera angle afterwards: the first repair also tinted the snow.
- Never announce the reel as finished before `qa.py` and your own look at the sheet.
