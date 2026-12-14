#!/usr/bin/env python3
"""قالب MoviePy: يركّب مقاطع صور + تعليق صوتي + نص على الفيديو.

الاستخدام:
    python3 compose.py
عدّل المسارات تحت. النسخة دي مكتوبة لـ MoviePy 2.x
(لو عندك 1.x، الاستيراد بيكون: from moviepy.editor import *)
"""
from pathlib import Path

from moviepy import AudioFileClip, ImageClip, TextClip, CompositeVideoClip, concatenate_videoclips

# ------- الإعدادات -------
SCENES_DIR = Path("scenes")
AUDIO = Path("narration.wav")
OUTPUT = Path("output.mp4")
SIZE = (1080, 1920)     # شورتس / ريلز
FPS = 30
# -------------------------


def main() -> None:
    images = sorted(
        p for p in SCENES_DIR.iterdir()
        if p.suffix.lower() in {".jpg", ".jpeg", ".png"}
    )
    if not images:
        raise SystemExit(f"مفيش صور في {SCENES_DIR}")
    if not AUDIO.exists():
        raise SystemExit(f"ملف الصوت مش موجود: {AUDIO}")

    audio = AudioFileClip(str(AUDIO))
    per_scene = audio.duration / len(images)
    print(f"{len(images)} مشهد، {per_scene:.2f} ثانية لكل مشهد")

    clips = [
        ImageClip(str(img)).with_duration(per_scene).resized(SIZE)
        for img in images
    ]
    video = concatenate_videoclips(clips, method="compose")

    # سطر نصي ثابت فوق الفيديو (اختياري): شيله لو مش محتاجه
    caption = (
        TextClip(font="NotoNaskhArabic-Regular.ttf", text="عنوان الحلقة",
                 font_size=56, color="white")
        .with_position(("center", 140))
        .with_duration(video.duration)
    )

    final = CompositeVideoClip([video, caption]).with_audio(audio)
    final.write_videofile(str(OUTPUT), fps=FPS, codec="libx264", audio_codec="aac")
    print(f"تم: {OUTPUT.resolve()}")


if __name__ == "__main__":
    main()
