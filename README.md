# 一个 API Key 调多个大模型，我最近在用这个

做 AI 小工具最烦的就是每个模型一套 Key、一套账单。这个站叫蓝色大头鱼（ttyai.cc），一个接口兼容 OpenAI / Anthropic / Gemini 三种协议格式，改个模型名就能切换，按 token 用量扣费，每次调用花了多少后台能查明细。

适合：自己写脚本调模型、做 AI 小应用、想对比几个模型效果的人。
不适合：只想找个聊天网页的人，这个是给开发用的 API。

提醒一句：这类中转服务先小额充值测试稳定性，别一上来充大额，我自己也是小额在用。

注册链接：https://ttyai.cc/login?invite=KWWPJH
（这是我的邀请链接，你注册充值我有 10% 返利，不影响你的价格；不想走邀请链接也可以自己搜官网注册，下面的教程一样适用。）

下面是我整理的接入教程，从注册到跑通第一条请求，附 Python / Node.js / curl 三种可直接运行的示例，接口地址和模型名都是我 2026-12-26 在控制台实测核对过的。

## 第一步：注册并创建 API Key

1. 注册账号并登录控制台（注册链接见文末说明）。
2. 进入 API Keys 页面创建 Key。Key 只在创建时完整显示一次，立刻存好，不要发给任何人、不要提交到 Git 仓库。
3. 按需给 Key 设额度上限、过期时间和 IP 白名单，先小额充值测试。

## 第二步：确认 Base URL 和模型名

- 接口路径是 OpenAI 兼容格式：`POST /v1/chat/completions`，请求头 `Authorization: Bearer <你的Key>`。
- Base URL 实测确认（2026-12-26，账号控制台核对）：`https://ttyai.cc/v1`。若控制台以后变更，改环境变量 `TTYAI_BASE_URL` 即可，不用改代码。
- 模型名以控制台模型列表为准，会变动。先跑 `examples/list_models.py` 看你账号能用哪些模型，再把模型名填进示例。
- 2026-12-26 控制台实测快照：模型广场共 5 个模型（DeepSeek 2 个、GLM 1 个、GPT 2 个），分组倍率如 Deepseek低价 0.15x、Deepseek官转Key 0.275x、glm 0.3x、GPT 0.05x；`deepseek-v4.1-flash` 低价分组非高峰输入 ¥0.3/1M、输出 ¥1.2/1M，高峰（工作日 09:00-12:00、14:00-18:00）价格更高。价格和倍率会变动，以控制台为准。

## 第三步：跑通第一条请求

先设置环境变量（不要把 Key 写进代码）：

```bash
export TTYAI_API_KEY="sk-你的Key"
export TTYAI_BASE_URL="https://ttyai.cc/v1"   # 2026-12-26 实测确认
export TTYAI_MODEL="deepseek-v4.1-flash"   # 示例，2026-12-26 控制台实测可用
```

任选一种方式运行：

```bash
# Python（零依赖，只用标准库）
python3 examples/chat_python_stdlib.py

# Python（OpenAI SDK）
pip install openai
python3 examples/chat_python_openai.py

# Node.js 18+（内置 fetch，零依赖）
node examples/chat_node.mjs

# curl
bash examples/chat_curl.sh

# 查看可用模型列表
python3 examples/list_models.py
```

## 接入现有工具

Claude Code、Codex CLI、Cline、Continue 等支持自定义 Base URL 的工具，把 Base URL 和 Key 填进去即可，业务代码不用改。注意有些工具要填带 `/v1` 的地址、有些不要，以工具自己的文档为准，填错通常报 404。

## 常见问题

- **401**：Key 错了或已过期/被禁用，检查环境变量有没有多余空格。
- **404**：Base URL 路径不对，检查 `/v1` 该不该加，以控制台显示为准。
- **模型不存在**：模型名不是控制台里的原样字符串，先跑 list_models 对照。
- **余额不足**：控制台看余额和每次调用的用量明细，先小额充值验证再长期用。

## 风险提醒（说在前面）

- 这是第三方中转网关，不是模型厂商官方接口。上游渠道、模型真实性、长期稳定性都以你自己的实测为准。
- 中转服务有跑路和余额损失风险：小额充值、用多少充多少，重要项目别只依赖单一渠道。
- 不要把 Key 写进公开仓库、截图或聊天记录。

## 说明

注册链接：https://ttyai.cc/login?invite=KWWPJH

披露：这是我的邀请链接，你通过它注册充值，我会拿到充值额 10% 的佣金（首充和后续每次充值都是 10%，平台规则）；你的充值价格不受影响。不想走邀请链接也可以自己搜官网注册，教程内容一样适用。
