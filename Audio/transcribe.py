#!/usr/bin/env python3
"""يفرّغ ملف صوتي لنص + ملف ترجمة SRT.

بيستخدم faster-whisper (مجاني ومحلي، مفيش مفاتيح ولا إنترنت بعد التحميل الأول).
الاستخدام:
    python3 transcribe.py narration.wav
الناتج: narration.txt و narration.srt
"""
import sys
from pathlib import Path

from faster_whisper import WhisperModel

MODEL_SIZE = "medium"   # لو الجهاز ضعيف: "small" أو "base"
LANGUAGE = "ar"


def fmt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("الاستخدام: python3 transcribe.py narration.wav")
    src = Path(sys.argv[1])
    if not src.exists():
        sys.exit(f"الملف مش موجود: {src}")

    model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")
    segments, info = model.transcribe(
        str(src), language=LANGUAGE, vad_filter=True, word_timestamps=True
    )

    srt_lines, text_lines = [], []
    for i, seg in enumerate(segments, start=1):
        text = seg.text.strip()
        if not text:
            continue
        text_lines.append(text)
        srt_lines.append(
            f"{i}\n{fmt_time(seg.start)} --> {fmt_time(seg.end)}\n{text}\n"
        )

    src.with_suffix(".txt").write_text("\n".join(text_lines), encoding="utf-8")
    src.with_suffix(".srt").write_text("\n".join(srt_lines), encoding="utf-8")
    print(f"تم. اللغة: {info.language}، عدد المقاطع: {len(text_lines)}")
    print(f"النص: {src.with_suffix('.txt').resolve()}")
    print(f"الترجمة: {src.with_suffix('.srt').resolve()}")


if __name__ == "__main__":
    main()
