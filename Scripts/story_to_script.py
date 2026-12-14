#!/usr/bin/env python3
"""يحوّل موضوع درس لسكريبت فيديو قصير.

بيستخدم Ollama المحلي (مجاني، بدون إنترنت وبدون مفاتيح).
الاستخدام:
    python3 story_to_script.py topic.txt
الناتج: script.md
"""
import json
import sys
import urllib.request
from pathlib import Path

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:7b"

PROMPT = """أنت كاتب سكريبت لفيديوهات تعليمية قصيرة بالعربي.
الموضوع: {topic}

اكتب سكريبت فيديو مدته ٦٠ ثانية بالظبط، بالشكل ده:

المشهد ١ (٠-٥ ثانية)
الصورة: وصف المشهد
التعليق: الجملة اللي بتتقال

وكرر لحد آخر الفيديو. القواعد:
- جمل قصيرة، كل جملة تتقال في ٣ ثواني تقريبًا.
- عربي فصيح بسيط، بدون كلمات صعبة.
- كل مشهد له صورة واحدة واضحة تقدر تتعمل.
- في الآخر اكتب: "الوسم: " وبعده ٣ هاشتاجات.
"""


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("الاستخدام: python3 story_to_script.py topic.txt")
    topic = Path(sys.argv[1]).read_text(encoding="utf-8").strip()

    payload = json.dumps(
        {
            "model": MODEL,
            "prompt": PROMPT.format(topic=topic),
            "stream": False,
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        OLLAMA_URL, data=payload, headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:  # noqa: BLE001
        sys.exit(f"مش قادر أوصل لـ Ollama على {OLLAMA_URL}: {exc}\nشغّل: ollama serve")

    out = Path("script.md")
    out.write_text(data.get("response", ""), encoding="utf-8")
    print(f"تم. السكريبت في {out.resolve()}")


if __name__ == "__main__":
    main()
