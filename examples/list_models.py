"""查看账号可用模型：python3 examples/list_models.py"""
import json
import os
import urllib.request

BASE_URL = os.environ.get("TTYAI_BASE_URL", "https://ttyai.cc/v1")
req = urllib.request.Request(
    f"{BASE_URL}/models",
    headers={"Authorization": f"Bearer {os.environ['TTYAI_API_KEY']}"},
)
with urllib.request.urlopen(req, timeout=30) as resp:
    data = json.load(resp)
for m in data.get("data", []):
    print(m.get("id"))
