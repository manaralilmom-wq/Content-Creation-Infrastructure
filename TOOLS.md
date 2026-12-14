# جدول الأدوات الكامل

كل أداة هنا اتأكدت من مستودعها الرسمي على GitHub، والترخيص مأخوذ من المستودع نفسه مش من الذاكرة.

**قاعدة:** مفيش أداة مدفوعة في الجدول ده. لو أداة ليها نسخة مدفوعة، النسخة المجانية المفتوحة المصدر بس هي اللي مذكورة.

## ١) الأفكار والبحث وكتابة السكريبت

| الأداة | بتعمل إيه | الترخيص | المستودع |
|---|---|---|---|
| Ollama | تشغيل نماذج لغوية مفتوحة على جهازك بأمر واحد، بدون إنترنت وبدون فلوس | MIT | https://github.com/ollama/ollama |
| llama.cpp | نفس الفكرة بس أخف وأسرع، بيشتغل على أجهزة ضعيفة وبدون كارت شاشة | MIT | https://github.com/ggml-org/llama.cpp |
| LangChain | توصيل الخطوات ببعضها: بحث، كتابة، مراجعة، حفظ الناتج | MIT | https://github.com/langchain-ai/langchain |
| STORM | بحث عميق من مصادر ويطلع منه مقال أو سكريبت منظم | MIT | https://github.com/stanford-oval/storm |
| Prompt Engineering Guide | دليل كتابة البرومبت، بالأمثلة، ومترجم لعدة لغات | MIT | https://github.com/dair-ai/Prompt-Engineering-Guide |

## ٢) الصوت: تعليق صوتي وتفريغ وتنقية

| الأداة | بتعمل إيه | الترخيص | المستودع |
|---|---|---|---|
| Piper (النسخة المطوّرة) | تعليق صوتي محلي سريع، فيه أصوات عربية، بيشتغل على CPU | GPL-3.0 | https://github.com/OHF-Voice/piper1-gpl |
| Piper (النسخة القديمة) | نفس المحرك، المستودع الأصلي، متوقف عن التحديث لكن لسه شغال | MIT | https://github.com/rhasspy/piper |
| faster-whisper | تفريغ الصوت لنص بتوقيت، أسرع من whisper العادي وأخف | MIT | https://github.com/SYSTRAN/faster-whisper |
| OpenAI Whisper | التفريغ الأصلي، دقة عالية، تقيل شوية | MIT | https://github.com/openai/whisper |
| whisper.cpp | تفريغ على CPU بدون بايثون وبدون كارت شاشة | MIT | https://github.com/ggml-org/whisper.cpp |
| WhisperX | تفريغ بتوقيت دقيق لكل كلمة + تحديد مين اللي بيتكلم | BSD-2-Clause | https://github.com/m-bain/whisperX |
| Demucs | فصل الكلام عن الموسيقى والضجيج | MIT | https://github.com/facebookresearch/demucs |
| pydub | قص ودمج وتغيير مستوى الصوت بكود بايثون بسيط | MIT | https://github.com/jiaaro/pydub |
| eSpeak NG | صوت اصطناعي خفيف جدًا، للتجربة السريعة مش للفيديو النهائي | GPL-3.0 | https://github.com/espeak-ng/espeak-ng |

## ٣) الصور والرسوم

| الأداة | بتعمل إيه | الترخيص | المستودع |
|---|---|---|---|
| ComfyUI | توليد وتعديل صور بسير عمل مرئي، من غير كود | GPL-3.0 | https://github.com/Comfy-Org/ComfyUI |
| diffusers | توليد وتعديل صور بكود بايثون من Hugging Face | Apache-2.0 | https://github.com/huggingface/diffusers |
| rembg | إزالة خلفية الصورة بأمر واحد | MIT | https://github.com/danielgatis/rembg |
| Real-ESRGAN | تكبير الصور وتحسين جودتها | BSD-3-Clause | https://github.com/xinntao/Real-ESRGAN |
| OpenCV | معالجة صور وفيديو بكود، قص وتدوير وفلترة | Apache-2.0 | https://github.com/opencv/opencv |
| Pillow | تعديل الصور الأساسي: مقاس، كتابة، حفظ | MIT-CMU (HPND) | https://github.com/python-pillow/Pillow |
| Manim | رسوم متحركة تعليمية بالكود، ممتازة لشرح الرياضيات والخرايط | MIT | https://github.com/ManimCommunity/manim |

## ٤) المونتاج وإنتاج الفيديو

| الأداة | بتعمل إيه | الترخيص | المستودع |
|---|---|---|---|
| FFmpeg | قلب كل الشغل: تركيب، قص، ترجمة محروقة، تحويل صيغ، ضغط | LGPL-2.1+ أو GPL-2.0 حسب نسخة البناء | https://github.com/FFmpeg/FFmpeg |
| MoviePy | مونتاج بكود بايثون: لصق مقاطع، نص، صوت | MIT | https://github.com/Zulko/moviepy |
| ffmpeg-python | تشغيل أوامر FFmpeg من بايثون بشكل مرتب | Apache-2.0 | https://github.com/kkroening/ffmpeg-python |
| auto-subtitle | ترجمة تلقائية للفيديو من الصوت | MIT | https://github.com/m1guelpf/auto-subtitle |
| pysubs2 | تعديل ملفات الترجمة SRT/ASS بكود | MIT | https://github.com/tkarabela/pysubs2 |
| pyVideoTrans | ترجمة ودبلجة فيديو كامل بواجهة جاهزة | GPL-3.0 | https://github.com/jianchang512/pyvideotrans |
| MoneyPrinterTurbo | فيديو قصير من نص واحد: سكريبت + صوت + مشاهد + ترجمة | MIT | https://github.com/harry0703/MoneyPrinterTurbo |
| ShortGPT | إطار لعمل فيديوهات قصيرة، آخر تحديث ٢٠٢٥ | MIT | https://github.com/RayVentura/ShortGPT |
| Editly | مونتاج بالإعدادات (ملف JSON) من غير كود | MIT | https://github.com/mifi/editly |
| Argos Translate | ترجمة بدون إنترنت، بتشتغل محلي | MIT | https://github.com/argosopentech/argos-translate |

## حاجات مستبعدة بقصد

- **أدوات بترخيص AGPL** زي MoneyPrinterV2: الترخيص مش من نفس عيلة MIT/Apache/GPL، وشروطه أقوى. مش موجودة هنا.
- **أدوات ليها نسخة مجانية بس مش مفتوحة المصدر** زي أدوات الفيديو السحابية: بتطلب حساب وبتغيّر شروطها في أي وقت.
- **أدوات بتشتغل بحسابك على موقع تاني** (بتنزّل فيديوهات أو بتبعت من حسابك): مش موجودة هنا، عشان مفيش أي حاجة تعرض حسابك للخطر.
