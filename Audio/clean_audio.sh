#!/usr/bin/env bash
# ينقّي التعليق الصوتي: يشيل الزن والهوا، ويظبط المستوى لمعيار البودكاست.
# الاستخدام: ./clean_audio.sh narration.wav
set -euo pipefail

IN="${1:?اكتب اسم ملف الصوت: ./clean_audio.sh narration.wav}"
OUT="${IN%.*}_clean.wav"

ffmpeg -y -i "$IN" \
  -af "highpass=f=85,lowpass=f=12000,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" \
  -ar 48000 -ac 1 "$OUT"

echo "تم: $OUT"
