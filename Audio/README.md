# Audio — التعليق الصوتي والتفريغ وتنقية الصوت

## الأدوات
- **Piper** (GPL-3.0): https://github.com/OHF-Voice/piper1-gpl — تعليق صوتي محلي، فيه ٣ أصوات عربية.
- **faster-whisper** (MIT): https://github.com/SYSTRAN/faster-whisper — تفريغ الصوت لنص بتوقيت.
- **WhisperX** (BSD-2-Clause): https://github.com/m-bain/whisperX — توقيت لكل كلمة.
- **Demucs** (MIT): https://github.com/facebookresearch/demucs — فصل الكلام عن الموسيقى.
- **pydub** (MIT): https://github.com/jiaaro/pydub — قص ودمج الصوت.
- **FFmpeg** (LGPL/GPL): https://github.com/FFmpeg/FFmpeg — تنقية وتحويل.

## التثبيت
```
pip install piper-tts faster-whisper pydub
```
وتأكد إن FFmpeg متثبت على الجهاز: https://ffmpeg.org/download.html

## الأصوات العربية في Piper
الأصوات المتاحة رسميًا (من قائمة الأصوات في مستودع piper-voices):
- `ar_JO-kareem-medium` — صوت رجالي، جودة متوسطة. **ده اللي نبدأ بيه.**
- `ar_JO-kareem-low` — نفس الصوت، أسرع وأخف، جودة أقل.
- `ar_JO-clartts-medium` — صوت تاني، جودة متوسطة.

نزّل الصوت مرة واحدة:
```
python3 -m piper_tts.download_voices ar_JO-kareem-medium
```

## الملفات الجاهزة
| الملف | بيعمل إيه |
|---|---|
| `tts_piper.sh` | يحوّل ملف نصي لتعليق صوتي WAV |
| `transcribe.py` | يفرّغ WAV/MP3 لنص + ملف ترجمة SRT |
| `clean_audio.sh` | ينقّي الصوت ويظبط مستواه |
| `requirements.txt` | الحزم المطلوبة |

## دورة الشغل
```
سكريبت (من مجلد Scripts)  →  tts_piper.sh  →  narration.wav
narration.wav  →  transcribe.py  →  subs.srt  (للترجمة على الفيديو)
narration.wav  →  clean_audio.sh  →  narration_clean.wav  (لو الصوت فيه ضجيج)
```

## ملاحظة مهمة
Piper بيشتغل على المعالج (CPU) وبطيء شوية في أول تشغيل لأن بيفتح الموديل كل مرة. لو هتولّد نصوص كتير ورا بعض، استخدم السيرفر المحلي بتاعه (مذكور في نفس المستودع) بدل ما تشغله كل مرة.
