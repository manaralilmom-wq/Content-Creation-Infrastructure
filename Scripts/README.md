# Scripts — الأفكار وكتابة السكريبت

## الأدوات
- **Ollama** (MIT): https://github.com/ollama/ollama — نموذج لغوي على جهازك.
- **llama.cpp** (MIT): https://github.com/ggml-org/llama.cpp — نفس الفكرة، أخف.
- **STORM** (MIT): https://github.com/stanford-oval/storm — بحث وتقرير منظم.
- **LangChain** (MIT): https://github.com/langchain-ai/langchain — ربط الخطوات.
- **Prompt Engineering Guide** (MIT): https://github.com/dair-ai/Prompt-Engineering-Guide — دليل البرومبت.

## التثبيت (مرة واحدة)
1. نزّل Ollama من الموقع الرسمي: https://ollama.com/download
2. في الطرفية (Terminal / CMD) اكتب:
```
ollama pull qwen2.5:7b
```
ده بينزّل نموذج بيفهم عربي كويس. لو الجهاز ضعيف استخدم `qwen2.5:3b`.

## الملفات الجاهزة
| الملف | بيعمل إيه |
|---|---|
| `run_local_llm.sh` | يشغّل النموذج ويبعتله طلب من ملف نصي |
| `story_to_script.py` | يحوّل موضوع الدرس لسكريبت فيديو بمشاهد وتوقيتات |
| `templates/prompt-idea.md` | قالب برومبت لتوليد ١٠ أفكار فيديو |
| `templates/prompt-script.md` | قالب برومبت لكتابة سكريبت كامل |

## طريقة الاستخدام
1. اكتب الموضوع في ملف `topic.txt`.
2. شغّل:
```
python3 story_to_script.py topic.txt
```
3. الناتج بيتحفظ في `script.md`، تراجعه وتعدّل فيه، وبعدها تنقله لمجلد `Audio` عشان التعليق الصوتي.

## نصيحة
النموذج المحلي مش زي النماذج الكبيرة، فخليه يكتب مسودة وبعدها عدّل بنفسك. القوالب مكتوبة عشان تطلع مسودة قريبة من أسلوبك من أول مرة.
