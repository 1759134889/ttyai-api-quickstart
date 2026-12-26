#!/usr/bin/env bash
# 用法：先 export TTYAI_API_KEY / TTYAI_MODEL，再 bash examples/chat_curl.sh
BASE_URL="${TTYAI_BASE_URL:-https://ttyai.cc/v1}"
curl -s "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer $TTYAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"model\": \"$TTYAI_MODEL\", \"messages\": [{\"role\": \"user\", \"content\": \"用一句话介绍你自己\"}]}"
echo
