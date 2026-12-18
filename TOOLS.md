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
| Demucs | فصل الكلام عن الموسيقى والضجيج | MIT | https://github.com/adefossez/demucs |
| pydub | قص ودمج وتغيير مستوى الصوت بكود بايثون بسيط | MIT | https://github.com/jiaaro/pydub |
| eSpeak NG | صوت اصطناعي خفيف جدًا، للتجربة السريعة مش للفيديو النهائي | GPL-3.0 | https://github.com/espeak-ng/espeak-ng |
| edge-tts | تعليق صوتي من نص بأصوات مايكروسوفت الطبيعية، فيه أصوات عربي كتير وبدون مفتاح API | LGPL-3.0 (ملف srt.py لوحده MIT) | https://github.com/rany2/edge-tts |
| ffmpeg-normalize | يوحّد مستوى الصوت في الفيديو كله، مايبقاش فيه حتة عالية وحتة واطية | MIT | https://github.com/slhck/ffmpeg-normalize |
| DeepFilterNet | يشيل دوشة الشارع والهوا وضوضاء الخلفية من الصوت بالذكاء الاصطناعي | MIT أو Apache-2.0، وانت تختار، والكود والموديلات تحت نفس الترخيصين | https://github.com/Rikorose/DeepFilterNet |
| pyannote | يعرف مين بيتكلم وامتى ويفصل المتكلمين عن بعض | MIT للكود، والموديلات مجانية بس محتاجة حساب Hugging Face وتوكن | https://github.com/pyannote/pyannote-audio |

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
| GFPGAN | يرمّم الوشوش المشوشة أو القديمة ويحسّن ملامحها | Apache-2.0، مع مكونات طرف تالت بتراخيصها | https://github.com/TencentARC/GFPGAN |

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
| auto-editor | يشيل السكتات والوقفات الميتة من الفيديو أوتوماتيك | Unlicense (ملك عام) | https://github.com/WyattBlue/auto-editor |
| GPT-code-video-skills (محلّل الفيديو المحلي بس) | بيطلع لوحة مشاهد وفريمات ومخطط `VIDEO.md` من فيديو مرجعي | MIT؛ بعض المواد المضمّنة Apache-2.0 حسب `NOTICE` | https://github.com/zhenbai123/GPT-code-video-skills |

## ٥) التحريك والموشن جرافيك

| الأداة | بتعمل إيه | الترخيص | المستودع |
|---|---|---|---|
| Motion Canvas | موشن جرافيك وشرح بالكود (TypeScript)، بيتزامن مع الصوت | MIT | https://github.com/motion-canvas/motion-canvas |
| Inochi2D | تحريك شخصيات 2D ودمى VTubing في الوقت الحقيقي | BSD-2-Clause | https://github.com/Inochi2D/inochi-creator |
| RIFE | يزوّد فريمات الفيديو (من ٣٠ لـ٦٠ مثلًا) عشان حركة أنعم أو Slow motion | MIT | https://github.com/hzwer/ECCV2022-RIFE |
| AnimatedDrawings | يحوّل رسمة بسيطة لشخصية بتتحرك وتمشي وتنط | MIT للكود والموديلات | https://github.com/facebookresearch/AnimatedDrawings |
| Anime.js | مكتبة JavaScript مجانية للموشن في المتصفح: تحريك العناوين والعدادات وتغييرات السرعة | MIT | https://github.com/juliangarnier/anime/tree/master |

## ٦) التنزيل

| الأداة | بتعمل إيه | الترخيص | المستودع |
|---|---|---|---|
| yt-dlp | ينزّل فيديو وصوت وترجمات بأعلى جودة من يوتيوب ومنصات كتير | Unlicense، ونسخة الويندوز الجاهزة فيها كود GPLv3 | https://github.com/yt-dlp/yt-dlp |

## مش مناسب لينا

أدوات من البوست والريل اللي اتبعتوا اتفحصت وطلعت ليها قيود تمنع استخدامها في شغل القناة:

| الأداة | بتعمل إيه | سبب الرفض |
|---|---|---|
| Wav2Lip | تحريك الشفايف في فيديو أو صورة عشان تطابق صوت جديد | ترخيصه مكتوب صريح في المستودع: استخدام شخصي أو بحثي بس، وممنوع تجاري. النسخة التجارية منه عند Sync Labs بفلوس. |
| [Explainer Video](https://github.com/doorlessai/explainer-video) | قوالب فيديوهات شرح بالكود، بتترندر محليًا من غير API مدفوع للصور أو الفيديو | كود MIT ومحركه بيدوّر على Chrome وEdge على ويندوز؛ أداء قوالب 3D والعربي ما اتجرّبوش. حزمة التعليمات كما هي بتوجّه المساعد لخدمات مدفوعة، فمش هنثبتها في خط الإنتاج. |
| [Banana 3 2.5D Parallax](https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md) | حركة كاميرا 2.5D من صورة بطبقات شفافة | كود MIT؛ الرندر المحلي من طبقات جاهزة ممكن على ويندوز من غير كارت منفصل (Python وOpenCV وFFmpeg)، ومفيش دعم عربي مطلوب لرندر الصور. فصل الطبقات تلقائيًا في المسار الموثّق بيعتمد على خدمة صور سحابية من Google، ومش مسار مجاني محلي مضمون. |
| [Concat (MCP)](https://github.com/jub0t/Concat) | مونتاج محلي مجاني، بيدعم عناوين عربي، وفيه نسخة ويندوز x64 | ترخيصه AGPL-3.0-or-later، وده خارج تراخيص القائمة. ويندوز عنده بديل للرندر على CPU، لكن مش كل المؤثرات مضمونة من غير كارت؛ تفريغ العربي على CPU مش متحقق منه. [الترخيص](https://github.com/jub0t/Concat/blob/main/LICENSING.md) · [الإصدارات](https://github.com/jub0t/concat/releases) |

وحاجات تانية مستبعدة بقصد:

- **أدوات بترخيص AGPL** زي MoneyPrinterV2: الترخيص مش من نفس عيلة MIT/Apache/GPL، وشروطه أقوى. مش موجودة هنا.
- **أدوات ليها نسخة مجانية بس مش مفتوحة المصدر** زي أدوات الفيديو السحابية: بتطلب حساب وبتغيّر شروطها في أي وقت.
- **أدوات بتشتغل بحسابك على موقع تاني** (بتنزّل فيديوهات أو بتبعت من حسابك): مش موجودة هنا، عشان مفيش أي حاجة تعرض حسابك للخطر.

## ملاحظات التشغيل (فحص ١٨ ديسمبر ٢٠٢٦)

الفحص اتعمل على المستودع الرسمي لكل أداة في التاريخ ده، والترخيص متقرّي من ملف الترخيص نفسه.

| الأداة | ويندوز من غير كارت شاشة قوي؟ | العربي | ملاحظات |
|---|---|---|---|
| edge-tts | أيوه، مفيش كارت شاشة خالص | أيوه، أصوات عربي كتير (مصري وسعودي وعماني)، والـREADME نفسه بيستخدم ar-EG-SalmaNeural | بيشتغل على خدمة مايكروسوفت أونلاين: محتاج إنترنت، مالوش مفتاح API، وممكن الخدمة تتغير من غير إنذار |
| WhisperX | أيوه على CPU، بس أبطأ من الكارت | أيوه، التفريغ متعدد اللغات | محتاج PyTorch، وتحديد المتكلمين جواه بيحتاج موديل pyannote |
| ffmpeg-normalize | أيوه | مالهاش علاقة باللغة | محتاج FFmpeg + بايثون ٣.١٠ أو أحدث |
| DeepFilterNet | أيوه، وفيه نسخة Rust سريعة على CPU | مالهاش علاقة | بيدعم ويندوز رسميًا، والموديلات جاهزة |
| pyannote | أيوه على CPU بس بطيء، والكارت أسرع | مالهاش علاقة | محتاج حساب Hugging Face مجاني وتوكن، وقبول شروط الموديل قبل التحميل |
| Demucs | أيوه على CPU | مالهاش علاقة | المستودع القديم facebookresearch/demucs اتأرشف في ٢٠٢٤، والنشط هو adefossez/demucs |
| auto-editor | أيوه، وفيه ملف exe جاهز لويندوز | مالهاش علاقة | بيشتغل بأمر واحد أو ببرنامج بواجهة |
| MoviePy | أيوه | النص العربي محتاج arabic-reshaper و python-bidi، وإلا الحروف تطلع مقطعة أو مقلوبة | بيشتغل مع FFmpeg |
| rembg | أيوه على CPU، أبطأ شوية | مالهاش علاقة | أول تشغيل بينزّل الموديل |
| Real-ESRGAN | أيوه على CPU، ونسخة ncnn بتطلب كارت بـVulkan | مالهاش علاقة | آخر تحديث ٢٠٢٤ |
| GFPGAN | أيوه، النسخة clean بتشتغل من غير CUDA | مالهاش علاقة | آخر تحديث ٢٠٢٤، وبيرمّم الوشوش بس |
| Motion Canvas | أيوه، محتاج Node.js بس | أيوه، فيه خاصية textDirection للـRTL | بيتعرض في المتصفح وبيتصدّر فيديو |
| Inochi2D | أيوه، فيه نسخة ويندوز جاهزة | مالهاش علاقة | لتحريك الشخصيات والدمى، مش بيولّد فيديو لوحده |
| AnimatedDrawings | مش مضمون على ويندوز، متجرب على ماك ولينكس بس | مالهاش علاقة | المستودع متأرشف (قراءة بس) ومحتاج بيئة بايثون خاصة |
| RIFE | أيوه على CPU بس بطيء جدًا | مالهاش علاقة | محتاج PyTorch، والأفضل كارت شاشة |
| yt-dlp | أيوه، ملف exe واحد | مالهاش علاقة | مسؤولية الاستخدام على المحتوى المسموح بيه |
| Anime.js | أيوه للحركة الأساسية في متصفح حديث على ويندوز، من غير كارت منفصل | ينفع تحريك عنوان عربي كامل بعنصر HTML مع `dir="rtl"`؛ تقسيم الحروف ممكن يقطّع الوصل ومش متحقق منه | المكتبة بتحرّك العناصر؛ مش محرّر فيديو. اسم «UI Lab» ظهر مع الأداة في الريل، لكن ما اتأكدناش من مستودع رسمي مستقل ليه. [التوثيق](https://animejs.com/documentation/) |
| GPT-code-video-skills (المحلّل المحلي) | أيوه؛ السكريبت الموثّق محتاج Python 3 وFFmpeg/ffprobe، من غير اعتماد معلن على GPU | بيحلّل القطع والفريمات والصوت بغض النظر عن اللغة؛ مش أداة تفريغ عربي. قوالب الحزمة موثّقة بالصيني والإنجليزي | الفحص على المحلّل المحلي بس ومن مستندات المشروع، مش موافقة على تشغيل كل الأدوات اللي الحزمة بتفهرسها. |
