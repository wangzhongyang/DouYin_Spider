# `mcs.zijieapi.com/list`（字节 MCS / AppLog 埋点）

> 抓包时间：2026-12-08、2026-12-09
> 来源：抖音 PC Web（`www.douyin.com`，推荐 / 精选页），已登录会话
> 方式：OpenCode 内置浏览器 Network 面板（请求体原文）

## 结论

这是字节的**通用 AppLog / MCS 埋点上报通道**，不是业务接口：

- 不负责播放量、曝光、观看历史，也不参与推荐去重。
- 事件是 SDK 内部行为（页面活跃、播放器性能、弹幕请求、IM 初始化、安全 SDK 等）。
- 浏览器按批发送，失败会重试；在当前网络下全部失败（见“可靠性”）。
- `feed_report_watch` 不应该调用它；播放/去重请用 `aweme/stats`、`history/write`、
  `homepage/impression`。

## 请求

```http
POST https://mcs.zijieapi.com/list?aid=6383&sdk_version=5.1.24_dy
Content-Type: text/plain;charset=UTF-8
Referer: https://www.douyin.com/
```

抓到的两个变体：

- `Content-Type: text/plain;charset=UTF-8`（`sendBeacon` 路径）
- `Content-Type: application/json; charset=UTF-8`（fetch 路径）

两种情况下 body 都是 **JSON 文本**。

请求头里**没有 Cookie、没有 `a_bogus`、没有 `x-secsdk-web-signature`**，只有
`content-type`、`referer`、UA 和 `sec-ch-ua*`。

`aid` 会随 SDK 变化：主站抓到过 `6383`，同页面的其它 SDK 抓到过 `7497`；
`sdk_version` 固定为 `5.1.24_dy`。

## Body 结构

最外层是数组，一次请求通常 1 个 batch（也见过 1 个 POST 里 2～3 个事件）：

```json
[
  {
    "events": [
      {
        "event": "hover_progress",
        "params": "{\"enter_from\":\"recommend\",\"group_id\":\"...\"}",
        "local_time_ms": 1796742753185,
        "is_bav": 0,
        "ab_sdk_version": "...",
        "session_id": "uuid"
      }
    ],
    "user": {
      "user_unique_id": "<webid>",
      "user_type": 12,
      "user_id": "<uid>",
      "user_is_auth": true,
      "user_is_login": true,
      "device_id": "<webid>",
      "web_id": "<web_id>"
    },
    "header": {
      "app_id": 6383,
      "app_channel": "",
      "os_name": "mac",
      "os_version": "10_15_7",
      "device_model": "",
      "language": "zh-CN",
      "platform": "web",
      "sdk_version": "5.1.24_dy",
      "sdk_lib": "js",
      "timezone": 8,
      "tz_offset": -28800,
      "resolution": "1440x2560",
      "browser": "Chrome",
      "browser_version": "152.0.7977.167",
      "referrer": "",
      "referrer_host": "",
      "width": 1440,
      "height": 2560,
      "screen_width": 1440,
      "screen_height": 2560,
      "tracer_data": "{\"$utm_from_url\":1}",
      "custom": "{\"pathname\":\"/\",\"is_mainland\":1,\"is_client\":false,\"client_version\":\"\",\"first_install_time\":1768030943,\"douyin_pc_seo_page_id\":\"...\"}"
    },
    "local_time": 1796746340,
    "verbose": 1
  }
]
```

关键点：

- `events[].params` 是**二次编码的 JSON 字符串**，不是对象；解析时要先
  `json.loads(event["params"])`。
- `header.tracer_data` / `header.custom` 也是 JSON 字符串。
- `local_time` 是秒，`local_time_ms` 是毫秒。
- `session_id` 是 SDK 会话 UUID；`ab_sdk_version` 是逗号分隔的 AB 实验版本列表。

## 已见事件

| 事件 | 类别 | `params` 主要字段 |
|---|---|---|
| `_be_active` | 页面活跃 | `start_time / end_time / url / title / event_index` |
| `hover_progress` | 播放进度 | `enter_from / player_display_mode / group_id / x_timestamp / x_event_tirgger_duration / event_index` |
| `prf_task_data_size` | 播放器性能 | `group_id / task_type / cdn_size / pcdn_size / cdn_speed / pcdn_speed / load_dur / buffer_dur / vduration / vid / mediaType` |
| `link_play_failed` | 播放失败 | `group_id / is_pcdn / host / aweme_type / enter_from / src` |
| `danmaku_request` | 弹幕请求 | `enter_from / group_id / start_time / end_time / x_timestamp` |
| `danmaku_response` | 弹幕响应 | `group_id / status_code / http_code / danmaku_count / danmaku_main_status` |
| `browser_sys_info` | 浏览器信息 | 系统/浏览器环境 |
| `imsdk_init_success` / `imsdk_ws_connect` / `im_sdk_init_time` | IM SDK | 初始化耗时、WebSocket 连接 |
| `chat_page_ready_perf` / `pc_im_init_duration` | IM 性能 | 页面/初始化耗时 |
| `chat_notif_show` / `chat_streak_show` | IM 展示 | 通知/连续消息展示 |
| `web_bd_ticket_guard_consumer_response` | 安全 SDK | `path / logid / error_code / login_status / cookie_status / ...` |

事件名和参数由 SDK 内部决定，**随时可能变**，不是稳定 API。

## 发送行为与可靠性

- 一次页面加载就发了 **33 个 POST + 28 个 OPTIONS**（2026-12-09 抓到 62 条）；
  2026-12-08 的会话里累计 **151 个 POST**。
- 每个 POST 约 **2.8～8.3 KB**，通常 1～3 个事件。
- 当前网络下所有 `/list` 请求都是失败的：

```text
POST https://mcs.zijieapi.com/list?aid=7497&sdk_version=5.1.24_dy
net::ERR_SSL_PROTOCOL_ERROR
```

本机 `curl` 同样失败：

```text
curl: (35) TLS connect error: ... SSL routines::wrong version number
```

域名解析到 `103.216.136.164/165/166`（CDN），443 端口 TLS 握手失败。
浏览器/SDK 不会因此停止，仍会持续批量重试。

结论：这是一个**尽力而为、允许失败**的埋点通道，不能把业务逻辑建在它上面。

## 如果以后要调用

技术上可以按抓包重放：

```http
POST https://mcs.zijieapi.com/list?aid=6383&sdk_version=5.1.24_dy
Content-Type: text/plain;charset=UTF-8
Referer: https://www.douyin.com/

[{"events":[...],"user":{...},"header":{...},"local_time":...,"verbose":1}]
```

注意：

1. **先确认网络可达**：当前环境 TLS 直接失败。
2. `params` 必须是字符串化后的 JSON，不能直接放对象。
3. `session_id` / `ab_sdk_version` / `user` / `header` 要和当前会话一致，
   否则服务端可能直接丢弃。
4. 事件名、参数、`aid`、`sdk_version` 都可能随前端版本变化，不能当稳定协议。
5. 内容包含 `user_id`、`web_id`、页面路径，属于敏感数据；日志里不要落完整 body。

## 与播放/去重的关系

`mcs.zijieapi.com/list` 里虽然有 `prf_task_data_size`、`link_play_failed` 这类
播放器事件，但它们是**性能/行为埋点**，不是“播放量 +1”或“已看过”的业务信号。

抖音 PC Web 的播放/曝光/历史是另外三个接口：

```text
POST /aweme/v1/web/homepage/impression/
POST /aweme/v2/web/aweme/stats/          # play_delta=1
POST /aweme/v1/web/history/write/
```

MCP 侧对应 `feed_report_watch`，详见 README 的「推荐流与“已刷过”上报」。
