---
name: archify-diagram
description: مخطط تفاعلي HTML بصفحة واحدة من فكرة أو خطة أو خط إنتاج. استخدمها لما تحتاج تشرح نظام أو خطوات أو مقارنة لشخص مش هيقرا كود.
license: Apache-2.0 (الأداة من tt-a1i/archify)
---

# مخطط تفاعلي من فكرة

Archify بياخد ملف JSON بسيط ويطلع HTML واحد تفاعلي: تزووم، تبدّل بين ستايلات وثيم فاتح وغامق، وتصدّر صورة أو PDF أو فيديو. الملف بيشتغل لوحده من غير إنترنت ومن غير حساب.

## التثبيت

```bash
git clone --depth 1 https://github.com/tt-a1i/archify
cd archify/archify && npm i
```

## الأنواع العشرة

`architecture` (مكونات نظام)، `workflow` (خطوات وقرارات)، `sequence` (نداءات وردود)، `dataflow` (خط بيانات)، `lifecycle` (حالات)، `erd` (جداول)، `tree` (تفريعات)، `class`، `timeline` (أحداث بوقت)، `waterfall` (وين الوقت راح).

## الخطوات

1. اختار النوع، واكتب ملف JSON:

```json
{
  "schema_version": 1,
  "diagram_type": "architecture",
  "meta": {"title": "خط إنتاج فيديو القناة", "output": "pipeline.html", "quality_profile": "showcase"},
  "components": [
    {"id": "script", "type": "external", "label": "السكريبت", "sublabel": "الدرس مكتوب"},
    {"id": "voice", "type": "backend", "label": "التعليق الصوتي", "sublabel": "edge-tts / Piper"}
  ],
  "connections": [{"id": "c1", "from": "script", "to": "voice", "label": "نص"}],
  "layout": {"mode": "auto"}
}
```

سيب `layout: auto` وهو يوزّع العناصر. متحاولش تحسب إحداثيات بنفسك أول مرة.

2. أمر واحد بيبني ويتحقق:

```bash
node bin/archify.mjs finalize architecture pipeline.architecture.json pipeline.html --quality showcase --json
```

الـ`finalize` بيعمل أربع بوابات: تحقق من الـschema، تسليم، فحص، وفحص في متصفح حقيقي. لو رجّع `"status":"pass"` يبقى الملف جاهز.

3. شوف بعينك: افتح الـHTML أو اعمل سكرين شوت واقراه.

## اللي اتجرّب

مخطط «خط إنتاج فيديو القناة» بـ٦ مكونات وحدود وخمس وصلات، بعناوين عربي: عدّى كل البوابات في ٤.٣ ثانية، وطلع HTML واحد ٩٣٦ كيلو، والعربي جواه موصول صح.

## ملاحظات

- العربي في العناوين والـsublabels بيطلع صح. الوصلات القصيرة جدًا (كلمة واحدة) ممكن تطلع صغيرة، فاكتب وصف أوضح.
- الملف الناتج HTML واحد، يتبعت لأي حد يفتحه من غير تثبيت.
