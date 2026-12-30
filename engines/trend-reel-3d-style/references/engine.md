# Engine

## Project folder
`new_reel.sh` makes `<studio>/<reel>` with everything flat inside. Commands use relative paths, so run them from that folder.

| File | You edit it? | Role |
|---|---|---|
| `reel.py` | yes | `NAME`, `N` frames, `CUTS`, `NATIVE` ranges, `CALM` |
| `sets.py` | yes | `build()`: sets, lights, cast, props. Returns the world dict `W` |
| `d.py` | yes | director: one function per shot |
| `post.py`, `mix.py` | yes | titles and effects; music and sounds |
| `kit.py` | rarely | mesh builder `MB`, materials `mat`, `Noob`, `Rod` |
| `setkit.py` | rarely | rooms, lights, furniture, hats, `stage`, `finish` |
| `dirkit.py`, `postkit.py`, `mixkit.py` | rarely | helpers for the three files above |
| `r.py`, `go.sh`, `prev.sh`, `plan.py`, `render.sh`, `rife.py`, `chain.sh`, `qa.py`, `sheet.py`, `strip.py` | no | render, preview, plan, export, checks |

The two examples were written before the shared helper files, so their `sets.py`, `d.py`, `post.py` and `mix.py` carry their own copies of the helpers. New reels should import the kits, as the starter does.

## Coordinates
- Each set has its own origin, 40 units apart (`stage(now=0,late=40)`). In `d.py` you write positions relative to the set. In `sets.py`, `m.obj(name,col,(ox,0,0))` and `light(col,ox,...)` place things.
- x right, z up, y away from the camera. The back wall is at y=0; the floor runs towards -y; the camera is at y -9 to -15.
- Characters face -Y (the camera) at `yaw=0`. Positive yaw turns them to the viewer's right.
- Character units at scale 1: legs 2, torso 2 (hips z=2, shoulders z=3.5), head about 1.4. `x=0` is their middle.

## Characters
```python
c['kid']=Noob('kid',CH,(255,120,90),(70,90,200),.74,1.28)   # name, collection, shirt, trousers (rgb or material), scale, head size
c['kid'].decal('d_bolt.png',1.5); beanie(c['kid'])
```
Hats in `setkit`: `headphones mop beanie spikes curtains cap santa antlers dadhair(o,rgb) glasses`. Prints in `tex/`: `d_bolt d_geo d_hoops d_rad` (PNG with transparency; draw new ones in the style of `tex2.py`).

Pose with `P(name,(x,y,z),...)`. Everything is in character units and has a neutral default:

| Argument | Meaning |
|---|---|
| `yaw`, `tilt=(x,y,z)` | turn; tip the whole body |
| `pel=(x,y,z)` | hip position; z 2 standing, about 1.6 on a sofa, .5 on the floor |
| `lean`, `neck` | torso and head rotation in degrees (x forward, y sideways, z twist) |
| `A`, `B` | hand targets, A is +x (viewer's right). Rest (1.6,0,2.05), up (2.1,-.7,5) |
| `pA`, `pB` | elbow direction |
| `fA`, `fB`, `kA`, `kB` | foot targets and knee direction |
| `sq`, `tsq`, `nk` | head squash, torso squash, neck stretch |
| `face` | a name from `references/faces.jpg`; `a_` = adult version |

Arms stretch a little to reach a target. To make a hand follow a prop, compute the prop first, then `loc_of(name,point,char)` gives the hand target, or `sw(char,p)` gives the hand's place in the set.

`runp(t,freq,stride,phase,armup)` returns a full running pose: `P('kid',(x,y,0),yaw=60,face='shockjoy',**runp(t,3.2,1.0,0,True))`.

## Shots
```python
S_=cuts(reel.CUTS+[reel.N])
@S_(0,'now','kid cheers')
def s0(t): ...          # t = seconds since this cut
```
Nothing is keyframed. Everything is hidden before each frame; `P`, `at`, `on` and `Rod.set` show what they place.

| Helper | Use |
|---|---|
| `K(t,(t0,v0),(t1,v1,ease),...)` | value over time, numbers or tuples; default ease is smooth |
| `sm out bk el` | eases: smooth, fast-then-slow, overshoot, elastic |
| `osc(t,freq,phase)` | endless sway: breathing, bobbing, shaking |
| `imp(t,t0,decay)` | hit at t0 that dies away: squash, camera shake |
| `mix(a,b,u)`, `cl(u)` | blend, clamp |
| `pick(t,[(0,'dead'),(.8,'jaw')])` | switch faces at times |
| `cam(from,to,fov,t,shake,roll)`, `dof(distance)` | camera |
| `at(obj,loc,rot,scale)` | place a prop in the set |
| `on(obj,matrix,loc,rot,scale)` | attach a prop, e.g. to `c.HM` (head) or `c.tor.matrix_basis` (chest) |
| `burst(objs,[times],t,origin,...)` | crumbs, confetti, chips |
| `rod(pencil,tip,direction,length)` | straight pencil; `pencil.set(path)` bends it |

## Building sets and props
`m=shell(ox,width,depth,height,wallmat,floormat)` starts a room. Add to `m`: `box cyl lathe sph tube`, then `pic plant plush sofa rug star flame`, then `m.obj(name,collection,(ox,0,0))`.
A prop is its own object in `W['props']`: `W['mug']=g.obj('mug',PR)`. `copies(obj,20,PR)` makes linked copies.
`mat(name,rgb,tex=,rough=,coat=,metal=,emit=,ecol=,alpha=,sheen=,bump=)` is cached by name: the first call sets the look, later calls with the same name reuse it.
Textures are drawn by `tex.py` and `tex2.py` (woods, marble, wallpaper, wraps, posters, chalkboard, fabric). They and the faces are drawn once per studio and kept in `assets/trend_tex` and `assets/trend_faces`. If you change those scripts, run them in the reel folder; copy the results to `assets/` to share them.
Window pictures for `pic()`: `dayw.jpg`, `sunw.jpg`. `night.jpg` and `day.jpg` are shifted for use on `box` and look split in `pic()`.

Ready-made sets to copy: hall, living room with tree, kitchen, armchair room, snowy entry, arch (`examples/christmas`); streamer room, bright kitchen, 90s bedroom, classroom, staircase (`examples/kids-vs-90s`).

## Rendering
- `go.sh <out> <spec> <samples> <percent>`; spec is `board` (1 per shot), `board2` (3 per shot), `12,40`, `0-90:3` or `@file`.
- Uses one process per two CPU cores (`PROCS=` to change). On 4 cores without a GPU a full frame costs about 10 s overall, so a 30 s reel takes about 2 h.
- Smoothing: `plan.py` finds quiet frame pairs in the same shot, with the same faces and props, and RIFE fills the middle frame. That saves about a fifth of the render. Anything fast, thin, popping or repeating goes in `NATIVE`. `CALM=0` renders every frame.
- `chain.sh` = render, smooth, titles, two MP4s. Safe to run again after a stop. `rm` a frame in `frames/` to re-render it. If you edit a set or shot, delete its `fNNNN.png` and the `mNNNN.jpg` next to it.
- Setup: `tools/setup.sh`. `bpy` only installs on the Python version its release was built for (5.x: 3.13).
