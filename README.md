# Video Agent — Ready to Run (Windows-friendly)

Two ways to auto-edit from a `media/` folder:

## Option 1 — FFmpeg-only (simplest)
- Script: `simple_agent.py`
- No Shotcut needed. Requires FFmpeg in PATH.
- Crossfades OFF by default. Add the word `crossfades` to your command to enable.
- Watermark/captions OFF by default. Add the words `watermark` and/or `captions` to enable.

**Quick start**
1) Install Python 3.10+
2) (Optional) `pip install -r requirements.txt`  (for pretty console + helpers)
3) Install FFmpeg and make sure `ffmpeg.exe` and `ffprobe.exe` are on PATH.
4) Drop raw clips/photos into `media/` (optional bg music into `Music/`).
5) Double-click `run_agent.bat` *or* run:
```
python simple_agent.py "make tiktok video 60"
```
Add features by keywords:
```
python simple_agent.py "make tiktok video 60 crossfades music watermark captions"
```

Output goes to `output/`.

## Option 2 — Shotcut/MLT backend (rock-solid transitions)
- Script: `melt_agent.py`
- Requires Shotcut installed (for `melt.exe`). If Shotcut lives elsewhere, edit the `MELT_EXE` line near the top of the script.
- Crossfades length is `FADE_SEC` (default 0.5s). Set to `0.0` for hard cuts.
- Watermark/captions: set environment variables (optional)
  - `WATERMARK_TEXT` = e.g. `@YourBrand`
  - `CAPTIONS_TEXT`  = e.g. `Open House • Sat 2–4`

**Run**
```
python melt_agent.py "make tiktok video 60"
```

## Folders
```
media/   -> put your raw clips and images here
Music/   -> optional: one music track
output/  -> final MP4s
```

## Tips & toggles
- Duration budget is parsed from your command (e.g., `60` means ~60 seconds).
- Portrait 1080×1920, 30 fps by default.
- Images auto-stay ~3s each; videos are trimmed to fit target.
- For MLT route: if `melt.exe` not found, edit `MELT_EXE` in `melt_agent.py`.

## Troubleshooting
- **FFmpeg not found**: install FFmpeg and restart your terminal so PATH updates.
- **Fonts**: both scripts force a real Arial font file on Windows to avoid fontconfig errors.
- **No output**: check the console notes—usually a missing tool or no media found.

— Enjoy!
