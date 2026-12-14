# Video_Automation — تركيب الفيديو والترجمة

## الأدوات
- **FFmpeg** (LGPL-2.1+ / GPL-2.0): https://github.com/FFmpeg/FFmpeg — التركيب والترميز وحرق الترجمة.
- **MoviePy** (MIT): https://github.com/Zulko/moviepy — مونتاج بكود بايثون.
- **ffmpeg-python** (Apache-2.0): https://github.com/kkroening/ffmpeg-python — أوامر FFmpeg من بايثون.
- **pyVideoTrans** (GPL-3.0): https://github.com/jianchang512/pyvideotrans — ترجمة ودبلجة بواجهة جاهزة.
- **auto-subtitle** (MIT): https://github.com/m1guelpf/auto-subtitle — ترجمة تلقائية.
- **pysubs2** (MIT): https://github.com/tkarabela/pysubs2 — تعديل ملفات الترجمة.
- **MoneyPrinterTurbo** (MIT): https://github.com/harry0703/MoneyPrinterTurbo — فيديو قصير من نص واحد.
- **Editly** (MIT): https://github.com/mifi/editly — مونتاج بإعدادات JSON.

## التثبيت
```
pip install moviepy ffmpeg-python pysubs2
```
و FFmpeg لازم يكون متثبت على الجهاز: https://ffmpeg.org/download.html

## الملفات الجاهزة
| الملف | بيعمل إيه |
|---|---|
| `build_video.sh` | يركّب فيديو من مجلد صور + تعليق صوتي + ترجمة SRT |
| `burn_subtitles.sh` | يحرق الترجمة على فيديو موجود |
| `compose.py` | قالب MoviePy: مقاطع + نص + صوت |
| `requirements.txt` | الحزم المطلوبة |

## أسرع طريقة: من الصور للفيديو
١. حط صور المشاهد في مجلد `scenes/` بالأسماء `01.jpg`، `02.jpg`، ... بنفس ترتيب السكريبت.
٢. حط التعليق الصوتي `narration.wav` وملف الترجمة `narration.srt` في نفس المجلد.
٣. شغّل:
```
./build_video.sh scenes/ narration.wav output.mp4
```
المدة بتتقسم على عدد الصور بالتساوي، والترجمة بتتحرق لو موجودة.

## ملاحظة عن العربي في الترجمة
FFmpeg بيرسم الترجمة بمكتبة libass، وبتقرأ العربي صح لو الخط فيه حروف عربية. لو ظهرت مربعات، حدد خط عربي في الأمر:
```
-force_style "FontName=Noto Naskh Arabic,FontSize=22"
```
لو الخط مش متثبت على الجهاز، نزّله من https://fonts.google.com/noto وسطّبه.

## تنبيه
الأوامر هنا بتشتغل على جهازك بس، ومفيش أي حاجة بترفع فيديو أو بتستخدم حسابك على أي منصة.
