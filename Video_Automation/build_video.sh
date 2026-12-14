#!/usr/bin/env bash
# يركّب فيديو من: مجلد صور + ملف صوت + ملف ترجمة (اختياري).
# الاستخدام: ./build_video.sh scenes/ narration.wav output.mp4 [portrait|landscape]
set -euo pipefail

SCENES="${1:?مجلد الصور: ./build_video.sh scenes/ narration.wav out.mp4}"
AUDIO="${2:?ملف الصوت: ./build_video.sh scenes/ narration.wav out.mp4}"
OUTPUT="${3:-output.mp4}"
ORIENT="${4:-portrait}"

if [ "$ORIENT" = "portrait" ]; then
  W=1080; H=1920
else
  W=1920; H=1080
fi

command -v ffmpeg >/dev/null || { echo "FFmpeg مش متثبت"; exit 1; }

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$AUDIO")
COUNT=$(find "$SCENES" -maxdepth 1 -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' \) | wc -l)
[ "$COUNT" -gt 0 ] || { echo "مفيش صور في $SCENES"; exit 1; }

PER=$(awk -v d="$DUR" -v n="$COUNT" 'BEGIN{printf "%.3f", d/n}')
echo "عدد المشاهد: $COUNT، مدة كل مشهد: ${PER} ثانية"

LIST=$(mktemp /tmp/scenes-XXXX.txt)
find "$SCENES" -maxdepth 1 -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' \) | sort | while read -r f; do
  printf "file '%s'\nduration %s\n" "$(readlink -f "$f")" "$PER" >> "$LIST"
done
LAST=$(find "$SCENES" -maxdepth 1 -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' \) | sort | tail -1)
printf "file '%s'\n" "$(readlink -f "$LAST")" >> "$LIST"

VF="scale=${W}:${H}:force_original_aspect_ratio=decrease,pad=${W}:${H}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30"
SRT="${AUDIO%.*}.srt"
if [ -f "$SRT" ]; then
  echo "هلاقي ترجمة: $SRT (هتتحرق على الفيديو)"
  VF="${VF},subtitles='${SRT}':force_style='FontName=Noto Naskh Arabic,FontSize=22,Alignment=2,MarginV=60'"
fi

ffmpeg -y -f concat -safe 0 -i "$LIST" -i "$AUDIO" \
  -vf "$VF" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest "$OUTPUT"

rm -f "$LIST"
echo "تم: $OUTPUT"
