"""The reel's clock. Everything reads this: renderer, titles, sound, export, checks."""
NAME='Friday_Night'          # final file name in out/
N=180                        # total frames at 30 fps
CUTS=[0,57,117]              # first frame of every shot (take these from the reference video)
NATIVE=[(20,34),(128,146)]   # frame ranges with fast, thin or popping action: always rendered, never smoothed
CALM=.5                      # share of quiet frame pairs whose middle frame may be smoothed in (0 = render everything)
