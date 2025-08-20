# video_agent.py
import os
import sys
import random
from pathlib import Path
from moviepy.editor import VideoFileClip, concatenate_videoclips, TextClip, CompositeVideoClip

MEDIA_DIR = Path("media")
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

def make_tiktok_video(target_seconds=60, watermark="@YourBrand"):
    # 1. Collect clips
    clips = []
    for file in MEDIA_DIR.glob("*.*"):
        if file.suffix.lower() in [".mp4", ".mov", ".avi", ".mkv"]:
            try:
                clip = VideoFileClip(str(file))
                if clip.duration > 1:  # ignore super-short
                    clips.append(clip)
            except Exception as e:
                print(f"⚠️ Skipping {file}: {e}")

    if not clips:
        print("❌ No usable clips found in media/")
        return

    # Shuffle for variety
    random.shuffle(clips)

    # 2. Select clips until reaching ~target_seconds
    final_clips = []
    total_dur = 0
    for clip in clips:
        if total_dur >= target_seconds:
            break
        if total_dur + clip.duration > target_seconds:
            clip = clip.subclip(0, target_seconds - total_dur)
        final_clips.append(clip)
        total_dur += clip.duration

    print(f"🎬 Using {len(final_clips)} clips ~ {total_dur:.1f}s")

    # 3. Concatenate with audio
    final = concatenate_videoclips(final_clips, method="compose")

    # 4. Add watermark overlay (top-right)
    if watermark:
        txt = (TextClip(watermark, fontsize=48, font="Arial-Bold", color="white")
               .on_color(size=(final.w // 3, 80), color=(0,0,0), pos=("center", "center"), col_opacity=0.35)
               .set_duration(final.duration)
               .set_pos(("right","top")))
        final = CompositeVideoClip([final, txt])

    # 5. Export
    out_path = OUTPUT_DIR / f"final_{random.randint(1000,9999)}.mp4"
    final.write_videofile(str(out_path), codec="libx264", audio_codec="aac", threads=4, preset="ultrafast")

    print(f"✅ Saved video: {out_path}")

if __name__ == "__main__":
    # default 60s if not specified
    target = 60
    if len(sys.argv) > 1:
        try:
            target = int(sys.argv[1])
        except:
            pass
    make_tiktok_video(target_seconds=target)
