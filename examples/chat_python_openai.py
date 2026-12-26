"""OpenAI SDK 调用：pip install openai 后运行"""
import os

from openai import OpenAI

client = OpenAI(
    base_url=os.environ.get("TTYAI_BASE_URL", "https://ttyai.cc/v1"),
    api_key=os.environ["TTYAI_API_KEY"],
)
resp = client.chat.completions.create(
    model=os.environ.get("TTYAI_MODEL", "deepseek-v4.1-flash"),
    messages=[{"role": "user", "content": "用一句话介绍你自己"}],
)
print(resp.choices[0].message.content)
print("usage:", resp.usage)
