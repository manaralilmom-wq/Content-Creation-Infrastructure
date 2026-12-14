# Visuals — الصور والرسوم المتحركة

## الأدوات
- **ComfyUI** (GPL-3.0): https://github.com/Comfy-Org/ComfyUI — توليد صور بسير عمل مرئي بدون كود.
- **diffusers** (Apache-2.0): https://github.com/huggingface/diffusers — نفس الشغل بكود بايثون.
- **rembg** (MIT): https://github.com/danielgatis/rembg — إزالة الخلفية.
- **Real-ESRGAN** (BSD-3-Clause): https://github.com/xinntao/Real-ESRGAN — تكبير الصور.
- **OpenCV** (Apache-2.0): https://github.com/opencv/opencv — معالجة صور وفيديو.
- **Pillow** (MIT-CMU): https://github.com/python-pillow/Pillow — تعديل الصور الأساسي.
- **Manim** (MIT): https://github.com/ManimCommunity/manim — رسوم متحركة بالكود.

## التثبيت
```
pip install rembg pillow opencv-python manim
```
ComfyUI و Real-ESRGAN ليهم تثبيت منفصل، الخطوات في مستودع كل واحد منهم (اللينكات فوق).

## الملفات الجاهزة
| الملف | بيعمل إيه |
|---|---|
| `remove_bg.py` | يشيل خلفية صورة أو مجلد صور كامل |
| `upscale.md` | خطوات تكبير الصور بـ Real-ESRGAN |
| `manim_example.py` | مشهد جاهز للبدء في Manim |
| `prompt_templates.md` | قوالب برومبت جاهزة لتوليد الصور |

## ملاحظة عن العربي في Manim
Manim مش بيكتب عربي صح لوحده. محتاج مكتبتين: `arabic-reshaper` و `python-bidi`، وتكتب النص بالشكل ده:
```python
import arabic_reshaper
from bidi.algorithm import get_display
text = get_display(arabic_reshaper.reshape("مرحبا"))
```
وبعدها تحط النص في `Text(text)`. الخط لازم يكون فيه حروف عربية.

## نصيحة عملية
مش كل مشهد محتاج توليد صورة. الصور الجاهزة من مصادر مفتوحة (Unsplash و Pexels) أسرع وأخف، والتوليد احتياطه للمشاهد اللي مفيش لها صورة مطابقة.
