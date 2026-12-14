<div align="center">
  <p align="center">
    <a href="https://github.com/cv-cat/Douyin_Spider" target="_blank" align="center" alt="Go to Douyin_Spider Website">
      <picture>
        <img width="220" src="./author/logo.jpg" alt="Douyin_Spider logo">
      </picture>
    </a>
  </p>
  <div align="center">
      <a href="https://www.python.org/">
          <img src="https://img.shields.io/badge/python-3.9%2B-blue" alt="Python 3.9+">
      </a>
      <a href="https://nodejs.org/zh-cn/">
          <img src="https://img.shields.io/badge/nodejs-18%2B%20(optional)-lightgrey" alt="NodeJS 18+ (optional)">
      </a>
  </div>
  
  # 🎶DouYin_Spider
  
</div>


## ❤️Sponsor

<div align="center">

<a href="https://api.openai-next.com">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./author/sponsors/vectrust-dark.png">
    <img src="./author/sponsors/vectrust.png" alt="Vectrust" height="72">
  </picture>
</a>

**Sponsored by [Vectrust](https://api.openai-next.com) @ OpenDev Org & NextRouter Alliance**

<sub>[想出现在这里？](mailto:992822653@qq.com)</sub>

</div>

---

<div align="center">

[![FastAIToken](https://raw.githubusercontent.com/TheSmallHanCat/flow2api/main/static/sponsors/fastaitoken-banner.png)](https://www.fastaitoken.com/register?aff=48J4VXUABAAV)

</div>

**FastAIToken** 是面向开发者的 AI API 聚合平台，支持 OpenAI、Claude、Gemini 等主流大模型，兼容 OpenAI API 协议，可无缝接入 **Claude Code、Codex、Gemini CLI、Cherry Studio、Cline、Continue** 等各类 AI 开发工具。平台采用 **充值 1:1（1 元 = 1 美元 API 额度）**，帮助开发者以更低成本、更高效率地使用全球领先的大模型服务。

平台提供多个可选分组与公开状态页，开发者可根据成本、响应速度和稳定性自由选择不同渠道，并享受 **7×24 小时真人技术支持**（非机器人）。

**主要做 AI 开发接入？可以试试 [FastAIToken](https://www.fastaitoken.com/register?aff=48J4VXUABAAV)，兼容 Codex / Claude Code / Gemini CLI 等主流工具。**

---

**✨ 专业的抖音数据采集与交互解决方案，支持数据爬取、直播间监听、私信收发、创作者发布等功能**

大模型时代，自动化是每个开发者都绕不开的课题。
当你想让 AI Agent 真正落地到抖音——自动处理私信、感知直播间动态、驱动内容互动——第一道墙往往不是模型能力，而是**平台通信能力的缺失**。

本项目做的事很简单：把这道墙拆掉。

**⚠️ 严禁用于发布不良信息、违法内容！本项目仅供学习与技术研究使用，如有侵权请联系作者删除，后果自负。**

## 🌟 功能特性

- ✅ **多维度数据采集**
  - 用户主页信息 / 作品详情
  - 评论区数据（含多级回复）
  - 智能搜索（视频 / 用户 / 直播）
  - 关注 / 粉丝列表
  - 消息通知 / 收藏列表 / 推荐流
- 🎙️ **直播间实时监听**
  - 弹幕消息 / 礼物（含送礼对象）/ 进场 / 关注 / 点赞 / 房间热度
  - PK 实时事件 / PK 排行榜 / 直播间贡献榜
  - 直播间发送弹幕消息
  - 直播间点赞
- 💬 **抖音私信收发**
  - WebSocket 实时接收私信（文本 / 表情包 / 语音 / 图片 / 分享视频）
  - 主动发送私信（文本 / 图片 / 视频 / 文件 / 卡片）
  - ⚠️ **语音私信只支持接收；Web / 桌面端通道都不支持发送**（原因见「私信发送语音」一节）
  - 创建 / 查询会话列表
- 🤝 **互动操作**
  - 点赞视频
  - 发布评论 / 回复评论
  - 收藏 / 移动 / 取消收藏作品
- 📤 **创作者中心**
  - 发布图集 / 视频（支持可见范围、是否允许下载等设置）
- 🔑 **多种登录方式**
  - Cookie / 扫码登录 / 手机号验证码登录
- 🚀 **高性能架构**
  - 自动重试机制 / 断线重连
- 🔒 **安全稳定**
  - 抖音最新 API 适配
  - 异常处理机制
  - proxy 代理
- 🎨 **便捷管理**
  - 结构化目录存储
  - 格式化输出（JSON / EXCEL / MEDIA）

## 🎨效果图
### 处理后的所有用户
![image](https://github.com/cv-cat/DouYin_Spider/assets/94289429/3f3ff858-c443-4a68-bae6-1d16ef43011d)
### 某个用户所有的视频\图集
![image](https://github.com/cv-cat/DouYin_Spider/assets/94289429/fa6f5e65-7e3c-4abf-b140-cd20c33d3b43)
### 某个视频\图集具体的内容
![image](https://github.com/cv-cat/DouYin_Spider/assets/94289429/16cfc027-6186-4914-bca4-901f886a9b82)
### 某个直播时的具体弹幕发言和礼物数据
![image](https://github.com/cv-cat/DouYin_Spider/assets/94289429/e2cde1f1-6309-44fe-8aa3-bca2821bf30d)
### 保存的excel
![image](https://github.com/user-attachments/assets/5dfd8fb4-7597-4f54-af6a-9ab8ba766b7c)



## 🛠️ 快速开始
### ⛳运行环境
- Python 3.9+
- Node.js 18+（可选，仅部分直播 / 验证码场景会调用，主流程签名已全部纯 Python 实现）

### 🎯安装依赖
```
pip install -r requirements.txt
```

### 🎨配置文件

现在推荐只配置 `DY_COOKIES`：主站 `Auth` 会被作品接口、直播 REST/WebSocket 和创作者中心共同复用。
`DY_LIVE_COOKIES` 仍可作为旧版独立直播浏览器的显式覆盖，但不再是必填项。

配置文件在项目根目录.env文件中，将下图自己的登录cookie放入其中，cookie获取➡️在浏览器f12打开控制台，点击网络，点击fetch，找一个接口点开
![image](https://github.com/user-attachments/assets/6a7e4ecb-0432-4581-890a-577e0eae463d)

复制cookie到.env文件中（注意！登录抖音后的cookie才是有效的，不登陆没有用）
![image](https://github.com/user-attachments/assets/60291f3f-9b69-423f-8b11-167278d44639)

> ⚠️ 请在 `www.douyin.com` 登录后，从任意 `/aweme/v1/web/` 接口请求中复制**完整** cookie，确认其中包含 `UIFID` 字段。缺少 `UIFID` 时作品详情、搜索等接口会被风控拦截（`Uifid Not Found`）。

> `UIFID` 是推荐流接口响应下发的设备标识，复制完整 Cookie 后会自动带上，用户不需要手工生成或填写。

### 写接口的 dtrait 配置

发布、评论、点赞、收藏等写接口会发送按请求路径重算的 `x-tt-session-dtrait`。项目默认加载随包的 [utils/dtrait_profile.json](utils/dtrait_profile.json)，通常不需要额外配置；显式设置 `DY_DTRAIT_BLOB` 时会优先使用它。

`utils/dtrait_features.py` 是 dtrait 内层 VM 的纯 Python 实现，负责 Murmur3、特征标签、布尔位图和 base64 打包；档案里的渲染哈希是设备一次采样后复用的常量，外层 RSA/AES 则每次按请求路径和时间重新计算。

换设备时可以在 `.env` 中设置 `DY_DTRAIT_PROFILE` 指向自己的设备档案 JSON。抓取时在已登录的 `www.douyin.com` 打开开发者工具，在 Console 先执行下面的 hook，再回到页面触发一次点赞、收藏或评论请求：

```js
(() => {
  const aes = window.DTraitUcAesEncrypt;
  if (!aes?.encryptData) throw new Error('dtrait SDK 尚未初始化，请先刷新并等待页面加载完成');
  const original = aes.encryptData;
  aes.encryptData = function (...args) {
    for (const value of args) {
      const text = typeof value === 'string' ? value : JSON.stringify(value ?? '');
      try {
        const payload = JSON.parse(text);
        if (payload?.dtrait) console.log('DY_DTRAIT_BLOB=', payload.dtrait);
      } catch (_) {}
    }
    return original.apply(this, args);
  };
  console.log('dtrait hook installed; now trigger one write request');
})();
```

把 Console 打印的 `DY_DTRAIT_BLOB` 值复制到 `.env`。不要复制完整 Cookie 或 `x-tt-session-dtrait` 外层密文；外层头会由项目按当前路径和时间重新生成。

### 浏览器设备指纹（换机 / Mac）

`utils/fingerprint.py` 的默认档案是 Windows + Chrome 155。换设备时用 `DY_FP_*` 覆盖，保证 UA、`sec-ch-ua`、query 参数、`a_bogus` 和 Cookie 里的 `stream_recommend_feed_params` 是同一套设备；否则同一请求里会出现 Windows/Mac 两套值。

常用变量：

| 变量 | 含义 | Windows 默认 |
|---|---|---|
| `DY_FP_UA` | 完整 User-Agent | Windows Chrome 155 |
| `DY_FP_BROWSER_VERSION` / `DY_FP_ENGINE_VERSION` | 浏览器 / Blink 版本 | `155.0.0.0` |
| `DY_FP_PLATFORM` | `navigator.platform` | `Win32` |
| `DY_FP_OS_NAME` / `DY_FP_OS_VERSION` | query 里的 `os_name` / `os_version` | `Windows` / `10` |
| `DY_FP_PC_LIBRA_DIVERT` | query 里的 `pc_libra_divert` | `Windows` |
| `DY_FP_SEC_CH_UA` / `DY_FP_SEC_CH_UA_PLATFORM` | `sec-ch-ua*` 请求头 | Windows 品牌串 / `"Windows"` |
| `DY_FP_SCREEN_WIDTH` / `DY_FP_SCREEN_HEIGHT` | 屏幕逻辑分辨率 | `2560` / `1440` |
| `DY_FP_INNER_*` / `DY_FP_OUTER_*` / `DY_FP_AVAIL_*` | `a_bogus` 窗口几何 | 见 `utils/fingerprint.py` |
| `DY_FP_CPU_CORE_NUM` / `DY_FP_DEVICE_MEMORY` | 核数 / 内存 GB | `20` / `32` |
| `DY_FP_WEBGL_VENDOR` / `DY_FP_WEBGL_RENDERER` | WebGL 厂商 / 渲染器 | Windows NVIDIA |
| `DY_FP_ACCEPT_LANGUAGE` | 请求头语言 | `zh-CN,zh;q=0.9,...` |
| `DY_FP_SUPPORT_DASH` | 主站 `support_dash` | `1`（Mac 实录为 `0`） |
| `DY_FP_ARCHITECTURE` | 登录 Cookie 的 `architecture` | `amd64`（Mac M 系列用 `arm`） |

Mac 示例（本机 Mac mini M2 / Chrome 158，值来自 Chrome CDP 实录）：

```dotenv
DY_FP_UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36'
DY_FP_BROWSER_VERSION='158.0.0.0'
DY_FP_ENGINE_VERSION='158.0.0.0'
DY_FP_PLATFORM='MacIntel'
DY_FP_OS_NAME='Mac OS'
DY_FP_OS_VERSION='10.15.7'
DY_FP_PC_LIBRA_DIVERT='Mac'
DY_FP_SUPPORT_DASH='0'
DY_FP_SEC_CH_UA='"Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"'
DY_FP_SEC_CH_UA_PLATFORM='"macOS"'
DY_FP_ACCEPT_LANGUAGE='zh-CN,zh;q=0.9'
DY_FP_CPU_CORE_NUM='8'
DY_FP_DEVICE_MEMORY='16'
DY_FP_SCREEN_WIDTH='1440'
DY_FP_SCREEN_HEIGHT='2560'
DY_FP_INNER_WIDTH='1440'
DY_FP_INNER_HEIGHT='2363'
DY_FP_OUTER_WIDTH='1440'
DY_FP_OUTER_HEIGHT='2450'
DY_FP_AVAIL_WIDTH='1440'
DY_FP_AVAIL_HEIGHT='2450'
DY_FP_WEBGL_VENDOR='Google Inc. (Apple)'
DY_FP_WEBGL_RENDERER='ANGLE (Apple, ANGLE Metal Renderer: Apple M2, Unspecified Version)'
DY_FP_ARCHITECTURE='arm'
```

只改 UA 不改 `platform/os_name/pc_libra_divert` 会造成请求内部自相矛盾；换机时这几项要一起改。Mac 的 dtrait blob 仍需按上面「写接口的 dtrait 配置」从同一台机器抓取。



### 🚀运行项目
```
# 数据爬取
python main.py

# 直播间监听（弹幕 / 礼物 / 点赞等）
python -m dy_live.server <LIVE_ID>

# 抖音私信实时接收
python dy_apis/douyin_recv_msg.py

# 创作者中心快速发布图集 / 视频（先修改文件顶部的“用户配置”）
python quick_publish.py

# 远程 MCP 服务（OAuth 2.0 登录，对外暴露所有能力）
python -m mcp_server
```

### 🧩 MCP 服务（远程 / OAuth 2.0 / Cloudflare 隧道）

把上面这些能力原样包装成 MCP 工具，给 Claude Desktop / Cursor / ChatGPT 之类的客户端用。
**不改动任何已有入口**——这是纯新增的一层 HTTP + 鉴权 + 工具声明，抖音协议、签名、登录态、
发布链路全部复用 `dy_apis` / `utils` 里的现有实现。

#### 安装与启动

```bash
# MCP 依赖独立成一档，爬虫本体不需要装
pip install -r requirements-mcp.txt      # mcp>=1.30,<2
conda activate DouYin_Spider             # 项目事实上的运行环境（Python 3.10）

python -m mcp_server --check             # 先看配置与工具清单（不起服务）
python -m mcp_server                     # 起服务，默认 127.0.0.1:8765
```

#### `.env` 里新增的配置

```dotenv
MCP_HOST=127.0.0.1
MCP_PORT=8765
MCP_PUBLIC_URL=https://douyin.vbvcv.xyz   # 必须与隧道 ingress 的 hostname 一致
MCP_USERNAME=douyin                       # 登录页账号
MCP_PASSWORD=change-me                    # 登录页密码，务必改成自己的
MCP_ENABLE_WRITE=on                       # off = 只注册只读工具
MCP_WRITE_RATE_LIMIT=300                  # 写接口滑动窗口（次）
MCP_WRITE_RATE_WINDOW=600                 # 窗口秒数
MCP_LOGIN_MAX_FAILS=5                     # 同 IP 失败几次后锁定
MCP_LOGIN_LOCK_SECONDS=300
MCP_LOG_LEVEL=INFO                        # loguru 级别
MCP_LOG_DIR=logs                          # 相对项目根目录；每天一份，保留 3 天
```

`MCP_SECRET_KEY` 留空会自动生成到 `datas/mcp/secret.key`（0600），用于给
`/login?req=…` 链接签名；OAuth 状态存在 `datas/mcp/oauth.db`（SQLite，已 gitignore）。

#### 日志

- 默认写到项目根目录 `logs/mcp-YYYY-MM-DD.log`（可用 `MCP_LOG_DIR` 改目录）
- 每天 0 点切分，loguru 自动保留最近 **3 天**；`MCP_LOG_LEVEL` 控制级别
- uvicorn 的 access/error 日志也统一进同一份文件；launchd 的 stdout/stderr 已指向
  `/dev/null`，不会再产生无轮转的 `mcp.out.log` / `mcp.err.log`
- 私信发送日志会带 `server_message_id`、`trace_id`、`build/auth_type`；如果接口
  返回 `message=OK` 但回执 `status_code≠0`（例如 7911），会打 ERROR 并返回
  `ok=false`，不再把“已提交”伪装成“已送达”
- 每次工具调用会打一条 `tool_call name=... category=... ok=... ms=... client=...`
  （不含参数内容），用 `python -m mcp_server.tool_usage` 可按分类/工具汇总调用次数、
  失败率、平均/P95 耗时和未调用工具；旧日志只有 `CallToolRequest` 总数，无法按工具归因。
  业务层返回 `{"ok": false}`（例如私信发送收到 8610）也按 `ok=0` 记，不会因为
  没抛异常而统计成成功

#### 对外端点

| 路径 | 说明 |
|---|---|
| `POST /mcp` | MCP 端点（Streamable HTTP），需 `Authorization: Bearer <access_token>` |
| `GET /authorize` | 授权入口，校验 client / redirect_uri / PKCE 后跳到登录页 |
| `GET POST /login` | 用户名密码登录页（就是 `MCP_USERNAME` / `MCP_PASSWORD`） |
| `POST /token` | 授权码换 token / refresh 换 token |
| `POST /register` | 动态客户端注册（DCR，RFC 7591） |
| `POST /revoke` | 撤销令牌 |
| `GET /.well-known/oauth-authorization-server` | AS 元数据（RFC 8414） |
| `GET /.well-known/oauth-protected-resource/mcp` | 受保护资源元数据（RFC 9728） |
| `GET /healthz` | 免认证探活：版本 / 工具数 / issuer |

#### 客户端怎么接

浏览器类客户端（Claude Desktop / ChatGPT 连接器）：新建自定义连接器，URL 填
`https://douyin.vbvcv.xyz/mcp`，点连接后会自动打开登录页，输 `MCP_USERNAME` /
`MCP_PASSWORD` 即可，令牌自动保存并刷新。

配置文件类客户端（Cursor / Claude Code / Cline 等）：

```json
{
  "mcpServers": {
    "douyin": {
      "type": "http",
      "url": "https://douyin.vbvcv.xyz/mcp"
    }
  }
}
```

不做 DCR 的客户端可以预注册：`.env` 里填 `MCP_CLIENT_ID` / `MCP_CLIENT_SECRET` /
`MCP_CLIENT_REDIRECT_URIS`（逗号分隔）。

#### 推荐流与“已刷过”上报

`feed` 只拉推荐流，**不会**让抖音知道这条视频已经展示/播放过。PC 浏览器每切换一条
视频会额外发三个请求，MCP 侧对应 `feed_report_watch(aweme_id, author_id)`：

| 上报 | 浏览器接口 | 说明 |
|---|---|---|
| 曝光 | `POST /aweme/v1/web/homepage/impression/` | `aweme_ids` + `point_block=1`，body 为空 |
| 播放 | `POST /aweme/v2/web/aweme/stats/` | `aweme_type=0&item_id=...&play_delta=1&source=0` |
| 观看历史 | `POST /aweme/v1/web/history/write/` | `author_id / aweme_id / pre_item_id / pre_item_seen` |

`author_id` 取 `feed` 返回的 `aweme_list[].author.uid`；不传会再查一次作品详情。
只调 `feed` 不调 `feed_report_watch` 时，抖音侧没有“已看过”信号，隔一段时间可能
再次推荐同一条视频。

> `POST https://mcs.zijieapi.com/list?aid=6383&sdk_version=5.1.24_dy` 是字节的通用
> 埋点通道（`hover_progress` / `prf_task_data_size` / 弹幕等），**不是**播放/去重
> 信号，不需要为了推荐去重去调它。字段、body 结构和抓包失败情况见
> [docs/mcs-zijieapi-list.md](docs/mcs-zijieapi-list.md)。

#### 评论读取的分页与限流

`work_comments` 的 `limit` 只限制**一级评论**，`reply_limit` 限制每条一级评论下
的二级回复（默认都是 50，上限 200；`reply_limit=0` 表示不抓回复）。达到上限后
会立即停止翻页，不再像旧版本那样先把整个评论区抓完再裁剪。页与页之间默认等待
1 秒，可用 `DY_COMMENT_PAGE_DELAY` 调整；要抓某条评论的全部回复用
`comment_replies`。

> 2026-12-09 实测：高频调用后 `/aweme/v1/web/comment/list/` 会返回 HTTP 200 +
> 空 body，同时登录浏览器打开视频页也显示“服务异常，刷新拉取数据”；同一时间
> 二级回复接口、评论发布接口和 `iesdouyin` 的旧评论接口仍然可用。这类空响应
> 是接口侧的限流/风控，不是签名代码突然失效；降低读取频率、等待一段时间再试
> 比连续重试更有效。

#### 私信发送的 8610 / check_code=2

`im_send_text` 返回 `ok=false` 时要看 `message/send` 的 protobuf 回执，不能只看
`message=OK`：

| 字段 | 含义 |
|---|---|
| `body.100.3`（`send_status`） | `SendMessageStatus`：0 成功，2 会话校验不过，3 消息校验不过 |
| `body.100.5` / detail JSON `raw_check_code` | 2 = 服务端校验未通过 |
| detail JSON `status_code` | 业务错误码；2026-12-10 这次是 **8610** |
| detail JSON `tips` | 可读提示；这次为空 |

**2026-12-15 已定位根因：缺少发送前的 consistency action report。**

浏览器在每条 `message/send` 之前会先请求：

```
POST https://www.douyin.com/aweme/v1/im/consistency/action/report
```

body 是 `{"access_key": "...", "payload": "<base64>"}`，payload 加密内容里包含
本次消息的 `conversation_id` / `conversation_short_id` / **`client_message_id`**
/ `content_md5` / `msg_type`。服务端先登记这个 client_message_id，后面的
`message/send` 才会通过消息校验。

实测证据：

- 只拦截 `message/send`、让 report 正常发出 → 同一条 send 请求原样回放成功；
- 把 report 也拦掉 → **URL / headers / Cookie / body 完全不变也返回 8610**；
- 新 client_message_id 不先 report → 8610；先按同样格式补 report → 旧
  `ProtoBuilder` / `HeaderBuilder` 构造的请求直接送达。

因此现在的发送链路是：**action report → identity_security_token →
`message/send`**，统一在 `DouyinAPI._send_message_raw` 里完成；文本、图片、
视频、文件、表情、分享卡片、群聊都走同一条路径，不再使用浏览器模板。

report 加密参数（页面 action manager 实录）：

- key = `md5(access_key + "#" + uid)` 的 32 个 ASCII 字符
- AES-GCM，12 字节随机 IV，payload = `base64(iv + ciphertext + tag)`
- access_key 默认取当前页面值，可用 `DY_IM_REPORT_ACCESS_KEY` 覆盖

> 之前关于“TLS/HTTP2 指纹、Cookie 设备不一致、dtrait、bd-ticket client-data
> 是 8610 根因”的判断均已作废：它们不是阻塞点，问题在发送前少了 report。

8610/8611 仍然表示**未投递**。如果 report 请求失败，代码会直接抛错，不会再
发一条注定 8610 的 send。WS 直发 `cmd=100` 仍返回 8611，WS 不是绕过方案。

#### 私信接收（WebSocket 推送）

抖音**没有私信历史接口**，能拿到的只有 WebSocket 推送。所以 MCP 侧是一套
「常驻连接 + 内存环形缓冲 + 按 seq 增量取」的模型：

| 工具 | 作用 |
|---|---|
| `im_listen_status` | 看是否在连、连上没有、缓冲多少条、丢了多少、建连尝试次数/最近错误 |
| `im_listen_events(after_seq, limit, wait_seconds)` | 增量取新消息；`wait_seconds` 长轮询最多 25s |
| `im_listen_start` / `im_listen_stop` | 手动启停（默认开机自动连，`MCP_IM_AUTOSTART=on`） |

> 启动时建连要请求 `get_device_id`，开机 DNS/网络未就绪时可能失败。现在会在后台
> 按 5s→5min 指数退避自动重建接收器，不需要重启服务；`im_listen_status` 的
> `attempts` / `error` 可以看尝试次数和最近一次失败原因（连上后 `error` 清空）。

每条事件含：`seq`、`type`（7 文本 / 5 表情 / 17 语音 / 27 图片 / 8 分享视频 / 50001 已读回执）、
`uid`、**`conversation_type`（1 单聊 / 2 群聊）与 `chat_type`（single / group）**、
`conversation_id`、`conversation_short_id`、`index`、`server_message_id`，
以及 `text`（文本）或 `url`（媒体地址）、`ts` / `received_at`。

`50001` 是已读回执，不是聊天消息：`uid` 是读取方（自己或对方），`read_index` 是会话内
最后一条已读消息的 `index`（和普通消息的 `index` 可直接比较；不是时间戳，也不是
`server_message_id`）。`read_index=0` 表示回执没有具体位置（例如刚打开会话）。
同一条回执服务端可能重复推送，按 `(conversation_id, uid, read_index)` 幂等去重即可。

表情消息（type=5）额外带 `image_id / uri / package_id / display_name`，并把服务端原始
content 放在 `raw_content`（含 `width / height / image_type / aweType` 等，转发或精确
收藏时用）。

图片消息（type=27）额外带 `oid / skey / awe_type / encrypted / raw_content`。
PC IM 的 `cipher_v2` 图片是 AES-256-GCM 密文，客户端可直接用 `skey` 解密：
`key=skey`（32 字节 hex）、`iv=密文前 12 字节`、其余为 ciphertext+tag；
没有 `skey` 时 `url` 可能是明文图片。

> 群聊**现在可以收也可以发**：`im_conversations(conversation_type=2)` 拿群会话的
> `conversation_id / conversation_short_id / ticket`，再用
> `im_send_text_to_conversation(...)` 回复；`conversation_type` 默认 0 会自动识别
> 单聊/群聊（传 2 也兼容），传错类型或漏传都不会再卡在“取会话 ticket 失败”；
> ticket 留空会自动按「会话详情 → 会话列表」解析。`im_send_sticker_to_conversation`
> 和 `im_conversation_ticket` 同样支持自动识别。
> 还可直接从 `im_listen_events` 的群消息事件里取 `conversation_id / conversation_short_id`。
> 单聊的 `im_send_*`（按用户寻址）保持原样，内部仍是 `create_conversation(conversation_type=1)`。
>
> 群消息还支持这些附加能力（单聊文本工具同样可用）：
> - **@人**：`im_conversation_members` 查成员 uid，然后
>   `mentions=[{"uid": "53127236531", "name": "young🧐"}]`；工具会补 `@昵称 `、
>   `richTextInfos`（infoType 1/2）和 `mentioned_users`。
> - **表情**：`emoji_list` 返回可用 token（如 `[微笑]`），
>   `emojis=["[微笑]"]` 直接拼进正文；表情就是文本 token，客户端按 token 渲染。
> - **表情包**：`sticker_favorites` 列收藏、`sticker_collect` 收藏/取消收藏、
>   `im_send_sticker_to_conversation` 发到群；GIF 面板表情要传 `awe_type=501`，
>   消息贴纸用默认 510，否则 PC 端会显示“暂不支持该消息类型展示”。
> - **引用回复**：`im_listen_events` 事件里的 `server_message_id` 就是引用目标，
>   `reply={"server_message_id": ..., "uid": ..., "nickname": ..., "hint": ...}`；
>   content 的 `aweType` 会切成 703（TEXT_REF_MSG），并写入 `ref_msg_info`。

客户端用法：`im_listen_events(after_seq=0)` 拿全量 → 记下 `next_seq` →
下次 `after_seq=next_seq`，或者直接 `wait_seconds=20` 长轮询等新消息。
缓冲上限由 `MCP_IM_BUFFER` 控制（默认 5000），溢出时 `dropped` 会增加；
**服务停机期间的消息补不回来**（推送模型固有限制）。

延迟参考（实测，上海→抖音，经 Cloudflare 隧道）：单次接口往返约 0.6–0.8s；
私信推送到达 WS 后进缓冲是亚秒级，`im_listen_events` 一次取数约 0.4s。

> **发送成功 ≠ 送达**：PC IM 的 protobuf 信封会随网页版本变化。2026-12-06 网页实录
> 要求 `build_number=0d50935:feat/pc-im-group`（结尾没有 `B`）、`auth_type=1`；
> 旧值（`...groupB` / `4`）下 `message/send` 同样返回 `OK`，但抖音会静默丢弃消息。
> 现在发送函数会解析 `body.100` 回执：带 `server_message_id` 才算成功；若
> `status_code≠0`（例如 7911）会打 ERROR 并返回 `ok=false`，日志里同时带
> `trace_id` / `tips`，可直接定位。
> 另外账号被风控时也会出现同样的“发送方成功、接收方收不到”，需结合网页抓包和账号通知排查。

#### 私信发送语音：PC 通道（Web / 桌面端）都不支持

**结论：语音私信只能接收（type=17），本项目使用的 PC Web 通道和抖音聊天桌面端通道都无法发送。** 这是服务端能力限制，不是 content 字段没调对。

实测证据（2026-12-05，小号 → 大号，同一会话）：

| 通道 / 尝试 | 结果 |
|---|---|
| PC Web 文本 `type=7` | ✅ 送达 |
| PC Web 语音 `type=17`（接收端明文 content：`resource_url.uri/url_list` + `duration` + `md5` + `voice_wave`） | ❌ 返回 `{"cmd":100,"message":"OK"}`，接收端收不到 |
| PC Web 语音 `type=109`（`cipher_v2` 加密资源 `oid/skey/md5/data_size`） | ❌ 同上；发送端 WS 有回显，接收端无任何消息 |
| 桌面端 HTTP 重放（`imapi3-normal.zijieapi.com` + Web Cookie + 桌面 ticket） | ❌ 文本也不送达；服务端返回 `status_code=10509`「请前往「抖音聊天」官网，升级最新版本」 |
| 桌面端 App 自己发文本 | ✅ 送达 |
| 桌面端 App 发语音 | ❌ UI 没有发送入口（渲染层只支持接收 17 / 109） |

关键原因：

- PC Web 端没有语音录制/上传协议；`/aweme/v1/web/im/upload/config/v2` 只下发 `public_image_config` / `inner_image_config` / `public_file_config` / `public_image_config_v2`，**没有语音空间**。
- `ApplyUploadInner` 传 `FileType=audio` 返回 `30402 invalid fileType audio`；用真实语音空间 `douyin-user-audio-file` 返回 `30412 invalid space`。PC 的 STS 凭证只绑定到 `zhenzhen` / `maya_review` / `aweme_im_files` 三个空间。
- 移动端、桌面端、Web 端是三个不同主机：
  - Web：`imapi.douyin.com`
  - 移动：`api3-normal-c.amemv.com`
  - 桌面：`imapi3-normal.zijieapi.com`

  服务端按客户端通道过滤语音消息，换 content 结构无效。
- 桌面端 HTTP 重放虽然能读（`get_info_list` 正常返回 `status_code=0`），但写消息需要原生 SDK 的鉴权：`libimcppsdk.dylib` 会带 `X-Tt-Token` 和 `Request.token`，这两个值只在 App 进程内生成。纯 HTTP 重放即使补上桌面 ticket、`ext`、真实 device_id、真实 Cookie，也会被 `10509` 拒绝。

APK 反编译拿到的移动端协议（供后续对齐 / 抓包参考）：

- 语音 content 模型 `com.ss.android.ugc.aweme.im.sdk.chat.model.AudioContent`：
  `resource_url` / `md5` / `duration`（毫秒）/ `voice_wave` / `audio_content_type` / `ai_audio_text`，以及继承自 `BaseContent` 的 `aweType`。
- message_type：`17`（默认）或 `109`（AB 开启时，`aweType=10900` 的加密语音）。
- 明文上传：`POST {API_HOST}/aweme/v1/upload/file/`，multipart `file` / `md5` / `file_type=mpeg` / `conv_short_id`，返回 `data` 即 `resource_url`。
- 加密上传：`POST {API_HOST}/aweme/v1/im/audio/upload/`，返回 `uri/md5/skey/tkey`。
- `API_HOST = https://{getAPI_HOST_I_SNSSDK()}/aweme/v1/`。

桌面端注入的结论（2026-12-05 实测）：

- 抖音聊天 1.1.36 的 Electron fuses：`EnableEmbeddedAsarIntegrityValidation=Disabled`、`EnableNodeOptionsEnvironmentVariable=Enabled`。
- 用 `asar` 替换入口并在主进程注入本地接口可以让 hook 跑起来；但 App 重签名后 macOS Gatekeeper 报「文件已损坏」，ad-hoc 重签名后钥匙串 / 启动校验又会卡住。
- 不关 SIP、不用开发者证书的前提下，这条路不可行。

代码行为：`DouyinAPI.send_audio()` 和 `DouyinIMMedia.upload_audio()` 在缺少移动端抓包 payload 时会抛 `NotImplementedError`，**不会返回假成功**。

如果确实要发送语音，需要移动端协议 + `x-argus` 签名。iOS 实测 `*.amemv.com` 拒绝 MITM（`certificate unknown`，`www.baidu.com` / `aweme.snssdk.com` 正常），即对主 API 通道做了证书固定；Android 7+ 默认不信任用户安装的 CA，抖音使用自研 TTNet（与 iOS 同一套网络栈）。实际可行的路径只有：**一台能跑 Frida 的安卓环境（旧备用机 / root 模拟器 / 云手机），登录小号后直接调用 App 的上传与发送函数**。单纯 MITM 抓包不够，因为缺的是签名能力，不是请求格式。

接收端语音 content（type=17）供转发 / 保存参考：

```json
{
  "resource_url": {"uri": "douyin-user-audio-file/xxx.mpeg", "url_list": ["https://..."]},
  "duration": 2600,
  "md5": "音频文件字节 md5",
  "voice_wave": [0, 0.2375, 0.417, 0.4725],
  "ai_audio_text": ""
}
```

音频真实格式是 M4A/AAC-LC（44.1kHz 单声道，约 128kbps），`.mpeg` 只是扩展名。

#### Scope 与写操作

- `douyin.read`：所有查询类工具（用户、作品、评论、搜索、直播榜单、私信会话信息…）
- `douyin.write`：点赞、评论（含图片表情、@ 提及 `text_extra`）、收藏、发私信、直播间点赞/弹幕、创作者发布、下载/导出

默认 DCR 会把两个 scope 都给客户端。写操作额外受 `MCP_WRITE_RATE_LIMIT`（默认 300 次 / 600 秒）限流；
`MCP_ENABLE_WRITE=off` 时写工具根本不会注册（整个服务退化成只读）。

#### Cloudflare 隧道

```bash
cloudflared tunnel create douyin           # 一次性
cloudflared tunnel route dns douyin douyin.vbvcv.xyz
cloudflared tunnel --config ~/.cloudflared/config-douyin.yaml run
```

`~/.cloudflared/config-douyin.yaml`：

```yaml
tunnel: douyin
credentials-file: /Users/<you>/.cloudflared/<uuid>.json
ingress:
  - hostname: douyin.vbvcv.xyz
    service: http://127.0.0.1:8765
  - service: http_status:404
```

#### 排障

- `401 Authentication required`：客户端没拿到 token，检查 `/mcp` 响应头里的
  `resource_metadata` 是否公网可达。
- 工具报 `Uifid Not Found` 之类：`.env` 的 `DY_COOKIES` 失效了，先调 `auth_status` 确认。
- 公网 502：本地服务没起（`lsof -iTCP:8765`），或隧道 ingress 端口写错。
- 登录页提示“授权链接已过期”：链接有效期 10 分钟，回客户端重新发起连接。


### 🗝️注意事项
- `main.py` 是爬虫入口，可根据需求自行修改调用
- `dy_apis/douyin_api.py` 包含全部 API 接口封装，含直播间点赞、发消息、私信收发等
- `dy_live/server.py` 包含直播间 WebSocket 监听逻辑
- `dy_apis/douyin_recv_msg.py` 包含抖音私信 WebSocket 实时接收逻辑
- 私信**语音只支持接收**，Web / 桌面端通道都不支持发送（详见「私信发送语音：PC 通道（Web / 桌面端）都不支持」）
- `dy_apis/douyin_creator_api.py` 包含创作者中心上传 / 发布作品接口
- `dy_apis/login_api.py` 包含扫码、手机号验证码登录逻辑
- `dy_live/pk.py` 包含直播间 PK 事件解析
- `mcp_server/` 是远程 MCP 服务（OAuth 登录 + 工具包装）；直播**实时监听**没有做成 MCP 工具（长连接不适合请求-响应模型），仍用 `python -m dy_live.server`


## 🍥日志
   
| 日期       | 说明                                   |
| -------- | ------------------------------------ |
| 23/10/05 | - 项目完成。 |
| 23/10/17 | - 首次提交。 |
| 23/10/18 | - 监听直播间弹幕和礼物。 |
| 23/10/21 | - 新增搜索智能排序和限制时间。 |
| 23/10/21 | - 新增可视化界面到release v1.1.0。 |
| 23/10/25 | - 新增issue提出的输出直播间消息时包括用户等级。 |
| 23/10/28 | - 遇到验证码请手动点击！Fix Some Bugs。 |
| 23/11/11 | - 修复了很多很多大家的bug~~，关于v.dy格式的url正在处理 |
| 23/12/22 | - 修复了直播间监控 |
| 25/06/07 | - 开放所有之前闭源的代码，包括数据爬取和直播间监听 |
| 26/04/09 | - 修复直播间礼物信息接收（含送礼对象）；新增直播间点赞、直播间发弹幕；新增抖音私信实时接收（WebSocket）与主动发送功能 |
| 26/07/26 | - 签名算法全部改为纯 Python 实现，主流程不再依赖 Node.js；私信支持浏览器登录 |
| 26/08/30 | - 新增创作者中心发布图集 / 视频；新增扫码、手机号验证码登录 |
| 26/09/13 | - 新增直播间贡献榜接口 |
| 26/09/19 | - 新增直播间 PK 排行榜接口与 PK 实时事件监听 |
| 26/09/20 | - 对齐直播间弹幕发送与作品评论发布接口 |
| 26/09/27 | - 修复视频下载（CDN 需带 Referer，之前会把 403 页面存成 mp4）；单个作品下载失败时跳过，不再中断整批 |
| 26/11/23 | - 评论发布支持图片表情（`publish_comment` 新增 `sticker` 参数，字段对齐 PC Web 前端） |
| 26/11/24 | - 新增远程 MCP 服务：OAuth 2.0 登录 + 56 个工具 + Cloudflare 隧道（douyin.vbvcv.xyz），已有入口零改动；私信支持实时接收；评论支持 @ 提及（`text_extra`） |
| 26/11/24 | - MCP 工具补齐到 79 个：评论/搜索/粉丝/通知的游标分页、私信图集/网页/名片/任意卡片、创作者合集/热点/章节/封面参数、批量下载；修正 `visibility` 文档（1 = 仅自己可见）、`poi` 必须是对象、`douyin_api_call` 的只读标注与 `MCP_ENABLE_WRITE` 绕过问题 |
| 26/11/24 | - 私信支持群消息回复：新增会话列表（`im_conversations`，单聊/群聊分开查）、会话 ticket（`im_conversation_ticket`）、按会话发送（`im_send_text_to_conversation`，`conversation_type=2` 即群聊）；发送链路 `conversation_type` 参数化，不再写死 1 |
| 26/11/24 | - 群消息补齐 @人 / 表情 / 引用回复（工具数 84）：`im_conversation_members`（成员 uid）、`emoji_list`（表情 token）、`sticker_favorites` / `sticker_collect`（收藏表情包列表、收藏/取消收藏）、`im_send_sticker_to_conversation`（群发表情包，`awe_type` 501=GIF / 510=消息贴纸）、`im_send_text_to_conversation` 支持 `mentions` / `emojis` / `reply`；回复走 `aweType=703 + ref_msg_info`；私信 type=5 事件补充 `image_id / uri / package_id` 便于直接收藏 |
| 26/12/05 | - 明确私信语音能力边界：Web / 桌面端通道都不支持发送语音（仅支持接收 type=17）；补全 APK 反编译得到的移动端协议（AudioContent、message_type 17/109、`upload/file/` 与 `im/audio/upload/`）；记录桌面端 `10509` 原生鉴权与注入不可行的实测结论；`send_audio` / `upload_audio` 保持显式 `NotImplementedError` |
| 26/12/10 | - 私信发送回执补记 `send_status`（与业务 `status_code` 分开）；记录 `8610 / check_code=2` 为服务端临时风控：21:35-22:26 全部失败、23:09 未改代码恢复，重放网页请求 / 浏览器 XHR / 改签名参数均不能稳定复现；确认当前 pcim `webSocketLevel=PushOnly`，发送走 HTTP |
| 26/12/12 | - 实测私信 WS 直发：绕过 PC SDK 向 frontier WS 发 `cmd=100`，服务端回 `8611 / send_status=3 / check_code=2`，仍不投递；确认 `SendMsgHandler.forceHttp()` 硬编码 `true`，8610/8611 是消息校验层风控，与 HTTP/WS 通道无关 |
| 26/12/15 | - 定位私信 8610 根因：浏览器发送前会先提交 consistency action report 登记 client_message_id；纯 API 先发 AES-GCM 加密 report、再走既有 `message/send` 已实测送达。新增 `builder/im_report.py` 和可覆盖的 `DY_IM_REPORT_ACCESS_KEY`，不再需要浏览器模板 |
| 26/12/15 | - 修复群聊发送“取会话 ticket 失败”：`im_send_text_to_conversation` / `im_send_sticker_to_conversation` / `im_conversation_ticket` 的 `conversation_type` 默认改为 0 自动识别（按会话详情/列表回查），传错类型也会自动纠正；新增 `DouyinAPI.resolve_conversation` 返回真实类型、short_id 和 ticket |
| 26/12/15 | - 设备指纹支持整组切 Mac：`DY_FP_*` 覆盖 UA / `platform` / `os_name` / `pc_libra_divert` / `sec-ch-ua` / 屏幕 / WebGL / CPU 内存等，`Params`、`ProtoBuilder`、`a_bogus` 不再硬编码 `Win32`/`Windows`；本机 Mac mini M2 + Chrome 158 实测私信发送 `status_code=0`。默认值仍是 Windows，不影响未配置的机器 |

## 🤝 欢迎贡献 PR

本项目欢迎任何形式的贡献！如果你有新功能想法、Bug 修复或文档改进，欢迎提交 PR。

- Fork 本仓库并在新分支上开发
- 保持代码风格与现有代码一致
- PR 描述中请简要说明改动内容和目的
- 也欢迎通过 [Issue](https://github.com/cv-cat/DouYin_Spider/issues) 提出建议或报告问题

## 🧸额外说明
1. 感谢star⭐和follow📰！不时更新
2. 作者的联系方式在主页里，有问题可以随时联系我
3. 可以关注下作者的其他项目，欢迎 PR 和 issue
4. 感谢赞助！如果此项目对您有帮助，请作者喝一杯奶茶~~ （开心一整天😊😊）
5. thank you~~~

<div align="center">
  <img src="./author/wx_pay.png" width="400px" alt="微信赞赏码"> 
  <img src="./author/zfb_pay.jpg" width="400px" alt="支付宝收款码">
</div>


## 📈 Star 趋势

<a href="https://cvcat.site/star-history/svg?repos=cv-cat/DouYin_Spider&type=Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://cvcat.site/star-history/svg?repos=cv-cat/DouYin_Spider&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://cvcat.site/star-history/svg?repos=cv-cat/DouYin_Spider&type=Date" />
    <img alt="Star History Chart" src="https://cvcat.site/star-history/svg?repos=cv-cat/DouYin_Spider&type=Date" />
  </picture>
</a>



## 🍔 交流群

如果你对爬虫和 AI Agent 感兴趣，可以加入群聊一起讨论~

ps: 请加群，人满或者过期 issue | wx 提醒 | qq提醒

| group-1 | group-2 | group-3 | group-4 (2000人qq群) |
|:--:|:--:|:--:|:--:|
| <img width="280" alt="group1" src="https://cvcat.site/assets/group1.jpg" /> | <img width="280" alt="group2" src="https://cvcat.site/assets/group2.jpg" /> | <img width="280" alt="group3" src="https://cvcat.site/assets/group3.jpg" /> | <img width="280" alt="group3" src="https://cvcat.site/assets/group4.jpg" /> |


## 发布链二次验证（2026-10-17 逆向）

`create_v2` 可能返回 `x-tt-verify-passport-decision` 要求二次验证（HTTP 200 空 body）：

- **gateway_biz_verify**：`DYLoginApi` 可发起扫码二次验证闭环——
  `get_qrcode` 参数 `aid=6383`（勿用 2906，回 4031）+ `scene=secondary_verify` +
  `verify_scene=creator`，用户抖音 App 扫码后 `check_qrconnect` status=confirmed。
- **gateway_web_authlv_check**：认证等级不足，扫码不够（需短信/人脸/密码）。
  纯 HTTP 会话发码被 error_code=16 拒——建议用 cookie 导入（同设备已信任会话）。

安全相关对齐基线（2026-10-17）：UA/sec-ch-ua Chrome 155、PASSPORT_SDK 3.4.9 族、
dtrait 与真实设备逐字节一致、Cookie 头按浏览器 wire 顺序（`DouyinAuth.BROWSER_COOKIE_ORDER`）、
creator 域 msToken 走 ms_appid=2906 独立通道。
