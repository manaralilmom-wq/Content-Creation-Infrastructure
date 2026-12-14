#!/usr/bin/env bash
# يشغّل نموذج محلي عبر Ollama ويبعتله محتوى ملف نصي.
# الاستخدام: ./run_local_llm.sh prompt.txt
# المتطلبات: Ollama متثبت وشغال (ollama serve).
set -euo pipefail

MODEL="${MODEL:-qwen2.5:7b}"
INPUT="${1:?اكتب مسار الملف: ./run_local_llm.sh prompt.txt}"

if ! command -v ollama >/dev/null 2>&1; then
  echo "Ollama مش متثبت. نزّله من https://ollama.com/download"
  exit 1
fi

ollama run "$MODEL" < "$INPUT"
