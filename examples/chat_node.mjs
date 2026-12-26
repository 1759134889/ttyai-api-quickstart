// Node.js 18+ 内置 fetch，零依赖：node examples/chat_node.mjs
const baseUrl = process.env.TTYAI_BASE_URL || "https://ttyai.cc/v1";
const apiKey = process.env.TTYAI_API_KEY;
const model = process.env.TTYAI_MODEL || "deepseek-v4.1-flash";

const resp = await fetch(`${baseUrl}/chat/completions`, {
  method: "POST",
  headers: {
    Authorization: `Bearer ${apiKey}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model,
    messages: [{ role: "user", content: "用一句话介绍你自己" }],
  }),
});
const data = await resp.json();
console.log(data.choices?.[0]?.message?.content ?? data);
console.log("usage:", data.usage);
