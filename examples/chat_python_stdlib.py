"""零依赖调用 OpenAI 兼容接口：python3 examples/chat_python_stdlib.py"""
import json
import os
import urllib.request

BASE_URL = os.environ.get("TTYAI_BASE_URL", "https://ttyai.cc/v1")
API_KEY = os.environ["TTYAI_API_KEY"]
MODEL = os.environ.get("TTYAI_MODEL", "deepseek-v4.1-flash")

payload = {
    "model": MODEL,
    "messages": [{"role": "user", "content": "用一句话介绍你自己"}],
}
req = urllib.request.Request(
    f"{BASE_URL}/chat/completions",
    data=json.dumps(payload).encode(),
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
)
with urllib.request.urlopen(req, timeout=60) as resp:
    data = json.load(resp)
print(data["choices"][0]["message"]["content"])
print("usage:", data.get("usage"))
