#!/usr/bin/env bash
# يحوّل ملف نصي لتعليق صوتي باستخدام Piper (مجاني ومحلي).
# الاستخدام: ./tts_piper.sh script.txt [out.wav]
# المتطلبات: pip install piper-tts  +  تنزيل الصوت مرة واحدة:
#   python3 -m piper_tts.download_voices ar_JO-kareem-medium
set -euo pipefail

VOICE="${VOICE:-ar_JO-kareem-medium}"
INPUT="${1:?اكتب مسار ملف النص: ./tts_piper.sh script.txt out.wav}"
OUTPUT="${2:-narration.wav}"

if ! python3 -c "import piper_tts" 2>/dev/null; then
  echo "Piper مش متثبت. شغّل: pip install piper-tts"
  exit 1
fi

python3 -m piper_tts -m "$VOICE" --sentence-silence 0.25 -f "$OUTPUT" --input-file "$INPUT"
echo "تم: $OUTPUT"
