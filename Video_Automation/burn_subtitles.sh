#!/usr/bin/env bash
# يحرق ملف ترجمة SRT على فيديو موجود (بدون إعادة ترميز الصوت).
# الاستخدام: ./burn_subtitles.sh input.mp4 subs.srt output.mp4
set -euo pipefail

IN="${1:?input.mp4}"
SRT="${2:?subs.srt}"
OUT="${3:-output_subbed.mp4}"

[ -f "$SRT" ] || { echo "ملف الترجمة مش موجود: $SRT"; exit 1; }

ffmpeg -y -i "$IN" \
  -vf "subtitles='${SRT}':force_style='FontName=Noto Naskh Arabic,FontSize=22,Alignment=2,MarginV=60'" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a copy "$OUT"

echo "تم: $OUT"
