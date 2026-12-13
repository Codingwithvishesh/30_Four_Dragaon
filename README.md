# Four Dragons

Four dragon fractals grow from one point. A folded paper strip, coded in pure Python.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + math

## Setup
```bash
pip install pillow numpy imageio imageio-ffmpeg
```

## Run
```bash
python main.py
```

## Video (auto-saved)
When the run finishes, a vertical 1080x1920 (9:16) video named **four_dragons.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
The footer "made with ❤️ codingwithvishesh" is already added at the bottom of the video.
The run takes about 20 seconds. A turtle window opens and you can watch the four dragons growing.

## How it works
Fold a strip of paper in half again and again, then unfold it: the folds make the dragon curve. Python builds all 16,384 steps from that one folding rule, then turns the curve three times so four dragons grow from the center.

## Settings (top of main.py)
- `ORDER`: how many times the paper is folded (14 = 16,384 steps per dragon)
- `STEP`: steps drawn before the screen refreshes (smaller = slower growth)
- `BLOCK`: how often the color changes
- `HUES`: the starting color of each dragon
- `recorder.start(...)`: `every` = video speed, `zoom` = size of the picture

## Follow
Instagram: @codingwithvishesh
