"""私信网页端兜底发送。

HTTP ``/v1/message/send`` 返回 8610/8611（消息校验未过）时，用 Patchright
启动本机 Chrome，复用 ``.env`` 里的 Cookie 和持久 profile，在抖音网页聊天里
输入并点击发送。网页端是受信任的浏览器会话，实测可以绕过 API 侧的风控。

设计约束
- Patchright 的同步 API 绑定线程，所以单独起一个 daemon 线程持有
  Playwright/Chrome；MCP 工具线程只通过队列投递命令。
- profile 放 ``datas/`` 下（已 gitignore），保留 IndexedDB、bd-ticket-guard
  密钥和登录态；每次发送前仍注入当前 Cookie，避免 .env 更新后不生效。
- 默认走浏览器网络层模式：网页端只触发一次真实发送，CDP Fetch 改写浏览器
  protobuf 里的 content/mentioned_users/ref_msg_info，支持文本、@、引用、
  表情；只有 CDP Fetch 不可用时才退回“输入正文 + 点击发送”的纯文本 UI 模式。
"""
from __future__ import annotations

import base64
import queue
import re
import threading
import time
from concurrent.futures import Future, TimeoutError as FutureTimeout
from pathlib import Path
from typing import Any

from loguru import logger

CHAT_URL = "https://www.douyin.com/chat?isPopup=1"
HOME_URL = "https://www.douyin.com/"

# 页面加载后等待会话列表/登录框的上限。抖音首屏 IM 包较大，实测 8-15 秒。
CHAT_READY_TIMEOUT_MS = 45_000
# 等目标用户的 im/user/info 响应（昵称/头像）的上限。
TARGET_INFO_TIMEOUT_MS = 10_000
# 点击发送后等 message/send 回执的上限；response.body() 在 CDP Fetch
# 拦截后要等响应流收尾，实测 5-20 秒，这里留更长的宽限。
RECEIPT_BODY_TIMEOUT_S = 45
# 浏览器空闲多久后关闭，释放内存；下次发送会重新启动。
IDLE_CLOSE_SECONDS = 300
# 网络层模式的输入占位：真实内容在 CDP Fetch 层替换，这里只负责触发一次
# 真实发送，让 secsdk 生成 a_bogus/ticket-guard 签名。
PAYLOAD_PLACEHOLDER = "占位"


class BrowserSendError(RuntimeError):
    """浏览器兜底失败；``reason`` 是稳定的机器可读原因。"""

    def __init__(self, reason: str, message: str, **extra: Any):
        self.reason = reason
        self.extra = extra
        super().__init__(message)


def _avatar_key(url: str) -> str:
    """从抖音头像 URL 中提取稳定的资源标识，忽略尺寸/参数差异。"""
    if not url:
        return ""
    match = re.search(r"(aweme-avatar/[^?~]+)", url)
    if match:
        key = match.group(1)
        return re.sub(r"\.(?:jpe?g|png|webp|gif|avif)$", "", key, flags=re.I)
    return url.split("?", 1)[0]


def _text_of(node: Any) -> str:
    try:
        return (node.inner_text() or "").strip()
    except Exception:
        return ""


def _parse_receipt(body: bytes) -> dict:
    # 延迟导入，避免没装 Patchright 时导入本模块就触发抖音 API 的依赖链。
    from dy_apis.douyin_api import _parse_send_receipt

    return _parse_send_receipt(body)


class DouyinBrowserSender:
    """一个进程内共用一个浏览器线程；命令串行执行。"""

    def __init__(
        self,
        *,
        profile_dir: str | Path,
        headless: bool = True,
        channel: str = "chrome",
        timeout: int = 120,
        idle_seconds: int = IDLE_CLOSE_SECONDS,
    ):
        self.profile_dir = Path(profile_dir)
        self.headless = bool(headless)
        self.channel = channel or "chrome"
        self.timeout = max(30, int(timeout))
        self.idle_seconds = max(30, int(idle_seconds))
        self._queue: queue.Queue[dict | None] = queue.Queue()
        self._thread: threading.Thread | None = None
        self._lock = threading.Lock()

    # ── 对外接口 ─────────────────────────────────────────────
    def send_text(
        self,
        *,
        cookies: dict[str, str],
        text: str,
        target_uid: str = "",
        target_name: str = "",
        conversation_id: str = "",
        conversation_type: int = 1,
        rewrite: dict | None = None,
    ) -> dict:
        """在网页端发一条消息；返回结构化结果，不抛异常。

        ``rewrite`` 非空时走浏览器网络层模式：网页端只负责触发一次真实发送
        （拿到 secsdk 的 ``a_bogus``/ticket-guard 签名），CDP Fetch 在请求
        发出前解析浏览器自己的 protobuf，只替换 ``content`` /
        ``mentioned_users`` / ``ref_msg_info``。``a_bogus`` 不包含 body，
        整包重建会 8610，所以必须保留浏览器原 body 的其余字段。
        """
        self._ensure_worker()
        future: Future = Future()
        self._queue.put({
            "action": "send",
            "future": future,
            "cookies": dict(cookies or {}),
            "text": str(text),
            "target_uid": str(target_uid or ""),
            "target_name": str(target_name or ""),
            "conversation_id": str(conversation_id or ""),
            "conversation_type": int(conversation_type or 1),
            "rewrite": dict(rewrite or {}),
        })
        try:
            return future.result(timeout=self.timeout)
        except FutureTimeout:
            return {
                "ok": False,
                "via": "browser",
                "reason": "browser_timeout",
                "error": f"浏览器发送超过 {self.timeout}s 未完成",
            }

    def close(self) -> None:
        """请求浏览器线程退出；不等待，避免阻塞服务关闭。"""
        with self._lock:
            thread = self._thread
        if thread is not None and thread.is_alive():
            self._queue.put(None)

    # ── 工作线程 ─────────────────────────────────────────────
    def _ensure_worker(self) -> None:
        with self._lock:
            if self._thread is not None and self._thread.is_alive():
                return
            self.profile_dir.mkdir(parents=True, exist_ok=True)
            self._thread = threading.Thread(
                target=self._worker, name="douyin-im-browser", daemon=True
            )
            self._thread.start()

    def _worker(self) -> None:
        try:
            from patchright.sync_api import sync_playwright
        except Exception as exc:  # pragma: no cover - 依赖未安装时才走这里
            logger.error("浏览器兜底不可用：Patchright 未安装: {}", exc)
            self._fail_pending(exc)
            return

        try:
            with sync_playwright() as p:
                context = p.chromium.launch_persistent_context(
                    user_data_dir=str(self.profile_dir),
                    channel=self.channel,
                    headless=self.headless,
                    args=["--disable-blink-features=AutomationControlled"],
                    viewport={"width": 1440, "height": 900},
                )
                page = context.pages[0] if context.pages else context.new_page()
                logger.info("私信浏览器兜底已启动 profile={} headless={}", self.profile_dir, self.headless)
                try:
                    while True:
                        try:
                            command = self._queue.get(timeout=self.idle_seconds)
                        except queue.Empty:
                            logger.info("私信浏览器空闲，关闭以释放内存")
                            break
                        if command is None:
                            break
                        future: Future = command["future"]
                        try:
                            future.set_result(self._handle(page, context, command))
                        except BrowserSendError as exc:
                            future.set_result({
                                "ok": False,
                                "via": "browser",
                                "reason": exc.reason,
                                "error": str(exc),
                                **exc.extra,
                            })
                        except Exception as exc:
                            logger.exception("浏览器兜底发送异常")
                            future.set_result({
                                "ok": False,
                                "via": "browser",
                                "reason": "browser_exception",
                                "error": f"{type(exc).__name__}: {exc}",
                            })
                finally:
                    try:
                        context.close()
                    except Exception:
                        pass
        except Exception as exc:
            logger.error("私信浏览器启动失败: {}", exc)
            self._fail_pending(exc)

    def _fail_pending(self, exc: BaseException) -> None:
        """启动失败时唤醒已经排队的命令，避免调用方一直等到超时。"""
        while True:
            try:
                command = self._queue.get_nowait()
            except queue.Empty:
                return
            if command is None:
                continue
            future: Future = command["future"]
            if not future.done():
                future.set_result({
                    "ok": False,
                    "via": "browser",
                    "reason": "browser_unavailable",
                    "error": f"{type(exc).__name__}: {exc}",
                })

    # ── 单次发送 ─────────────────────────────────────────────
    def _handle(self, page: Any, context: Any, command: dict) -> dict:
        cookies = command["cookies"]
        text = command["text"]
        target_uid = command["target_uid"]
        target_name = command["target_name"]
        conversation_id = command["conversation_id"]
        conversation_type = command["conversation_type"]
        rewrite = command.get("rewrite") or {}

        if not text.strip():
            raise BrowserSendError("empty_text", "消息正文为空")

        user_info: dict[str, dict] = {}
        receipt: dict = {}

        def on_response(response: Any) -> None:
            url = response.url or ""
            if "/web/im/user/info/" in url:
                try:
                    payload = response.json()
                except Exception:
                    return
                for item in payload.get("data") or []:
                    uid = str(item.get("uid") or "")
                    if not uid:
                        continue
                    avatar = ((item.get("avatar_small") or {}).get("url_list") or [""])[0]
                    user_info[uid] = {
                        "nickname": str(item.get("nickname") or ""),
                        "avatar": avatar,
                    }
            elif "message/send" in url:
                logger.info(
                    "浏览器 message/send 回执 status={} method={} url={}",
                    response.status, response.request.method, url[:220],
                )
                try:
                    body = response.body()
                except Exception as exc:
                    logger.warning("浏览器 message/send 读取响应失败: {}", exc)
                    return
                logger.info("浏览器 message/send 回执 body_len={}", len(body or b""))
                if not body:
                    return
                try:
                    parsed = _parse_receipt(body)
                except Exception as exc:
                    logger.warning("浏览器 message/send 回执解析失败: {}", exc)
                    return
                logger.info(
                    "浏览器 message/send 回执解析 status_code={} send_status={} server_message_id={}",
                    parsed.get("status_code"), parsed.get("send_status"),
                    parsed.get("server_message_id"),
                )
                receipt.update(parsed)

        def wait_receipt(seconds: float) -> bool:
            """等待回执，同时 pump 页面事件。

            不能用 ``threading.Event.wait``：Patchright 同步 API 在同一线程
            派发事件，阻塞等待会让 ``response.body()`` 拿不到结果，实测一直
            卡到 wait 超时（5/20/45 秒都精确对齐）。
            """
            deadline = time.time() + max(0.0, seconds)
            while time.time() < deadline:
                if receipt:
                    return True
                try:
                    page.wait_for_timeout(100)
                except Exception:
                    return bool(receipt)
            return bool(receipt)

        def on_request(request: Any) -> None:
            url = request.url or ""
            if "message/send" in url:
                logger.info("浏览器 message/send 请求 method={} url={}", request.method, url[:220])

        def on_ws_frame(payload: Any, *, sent: bool) -> None:
            """抖音可能把发送切到 WS；从 PushFrame{payloadType=pb} 里取回执。"""
            if isinstance(payload, str):
                return
            try:
                from static import Live_pb2, Response_pb2

                frame = Live_pb2.PushFrame()
                frame.ParseFromString(payload)
                if frame.payloadType != "pb":
                    return
                if sent:
                    from static import Request_pb2

                    request = Request_pb2.Request()
                    request.ParseFromString(frame.payload)
                    if request.cmd == 100:
                        logger.info("浏览器 WS 发送 cmd=100 seq={}", request.sequence_id)
                    return
                response = Response_pb2.Response()
                response.ParseFromString(frame.payload)
                if response.cmd != 100:
                    return
                logger.info("浏览器 WS 回执 cmd=100 seq={} message={}", response.sequence_id, response.message)
                receipt.update(_parse_receipt(frame.payload))
            except Exception:
                return

        def attach_ws(ws: Any) -> None:
            try:
                ws.on("framesent", lambda payload: on_ws_frame(payload, sent=True))
                ws.on("framereceived", lambda payload: on_ws_frame(payload, sent=False))
            except Exception:
                pass

        page.on("websocket", attach_ws)

        # 监听必须在任何导航之前注册：实测在页面加载后注册 page 级监听会漏掉
        # message/send 的回执（消息已送达但事件不触发），和首次导航前注册的行为不同。
        page.on("response", on_response)
        page.on("request", on_request)

        def attach_page(new_page: Any) -> None:
            """聊天页可能被新开成另一个 tab；新 page 也要挂同一套监听。"""
            try:
                new_page.on("response", on_response)
                new_page.on("request", on_request)
                new_page.on("websocket", attach_ws)
            except Exception:
                pass

        context.on("page", attach_page)

        cdp = None
        net_seen = {"value": False}
        try:
            self._install_cookies(page, context, cookies)

            # 每次发送都重新加载聊天页：HTTP 侧刚创建/更新的会话会出现在列表顶部，
            # 也避免页面停在旧会话或旧登录态。
            try:
                page.goto(CHAT_URL, wait_until="domcontentloaded", timeout=CHAT_READY_TIMEOUT_MS)
            except Exception as exc:
                raise BrowserSendError("browser_load_failed", f"打开聊天页失败: {exc}") from exc

            if self._is_login_wall(page):
                raise BrowserSendError(
                    "browser_login_required",
                    "浏览器 profile 未登录抖音；请先运行 python -m mcp_server.im_browser login",
                )

            # 等首屏会话列表；没等到且出现登录框时给出明确原因。
            try:
                page.wait_for_selector(
                    ".conversationConversationItemwrapper",
                    timeout=CHAT_READY_TIMEOUT_MS,
                )
            except Exception as exc:
                if self._is_login_wall(page):
                    raise BrowserSendError(
                        "browser_login_required",
                        "浏览器 profile 未登录抖音；请先运行 python -m mcp_server.im_browser login",
                    ) from exc
                raise BrowserSendError(
                    "browser_chat_not_ready",
                    "抖音聊天页未加载出会话列表",
                ) from exc

            # im/user/info 是异步补的；等目标 uid 的昵称/头像出现。
            if target_uid:
                self._wait_for_target_info(page, user_info, target_uid)

            nickname = target_name or (user_info.get(target_uid) or {}).get("nickname", "")
            avatar = (user_info.get(target_uid) or {}).get("avatar", "")
            if not nickname:
                raise BrowserSendError(
                    "browser_target_not_found",
                    f"未拿到目标 {target_uid or conversation_id} 的昵称，无法在网页端定位会话",
                )

            item, matched_avatar = self._find_and_open_conversation(
                page, nickname, avatar, conversation_type
            )
            editor = page.locator('[contenteditable="true"]').first
            try:
                editor.wait_for(state="visible", timeout=15_000)
            except Exception as exc:
                raise BrowserSendError(
                    "browser_editor_not_found",
                    f"已找到会话 {nickname!r}，但没有出现输入框",
                ) from exc

            editor.click()
            page.keyboard.press("Meta+A")
            page.keyboard.press("Backspace")
            # 网络层模式只输入短占位，真实 body 在 Fetch 层改写；普通模式
            # 维持原来的“输入正文再点发送”。
            page.keyboard.type(PAYLOAD_PLACEHOLDER if rewrite else text, delay=25)
            page.wait_for_timeout(200)

            if rewrite:
                cdp = self._install_body_rewriter(context, page, rewrite, net_seen)

            send_button = page.locator("svg.e2e-send-msg-btn").first
            if not send_button.is_visible():
                raise BrowserSendError(
                    "browser_send_button_not_found",
                    "输入框已填入，但发送按钮不可见",
                )
            send_button.click()

            if rewrite and not net_seen["value"]:
                # Fetch 是异步事件，点击后要给 CDP 一点时间把请求暂停下来；
                # 立刻判断会把“还没到”误判成“没发请求”。
                deadline = time.time() + 10
                while time.time() < deadline and not net_seen["value"]:
                    page.wait_for_timeout(200)
                if not net_seen["value"]:
                    # Fetch 已开启却没截到 message/send：不能把“输入框清空”
                    # 当成功，否则会把占位文本当成真实结果报给调用方。
                    raise BrowserSendError(
                        "browser_net_no_request",
                        "已点击发送，但没有截获到 message/send 请求",
                        body_replaced=False,
                    )

            if not wait_receipt(1.0):
                # 当前 PC IM 偶尔把发送放到 Playwright 看不到的 worker/通道里：
                # 消息已送达，但 page 的 request/response/websocket 事件都没有。
                # 这时用输入框是否清空作为“UI 已接受发送”的兜底信号，再由工具层
                # 用 IM 事件缓冲确认（见 tools/im.py），避免误报失败后重复发送。
                deadline = time.time() + RECEIPT_BODY_TIMEOUT_S
                while time.time() < deadline:
                    try:
                        current = editor.inner_text().replace("\u200b", "").strip()
                    except Exception:
                        current = ""
                    if not current:
                        # response.body() 实测要等 5 秒左右才拿到 129 字节
                        # 回执；这里必须等完整超时，不能只等 5 秒。
                        wait_receipt(RECEIPT_BODY_TIMEOUT_S)
                        break
                    page.wait_for_timeout(250)

            if receipt:
                delivered = (
                    receipt.get("status_code") == 0
                    and bool(receipt.get("server_message_id"))
                )
                result = {
                    "ok": delivered,
                    "via": "browser",
                    "delivery": "receipt",
                    "body_replaced": bool(rewrite),
                    "server_message_id": receipt.get("server_message_id", 0),
                    "status_code": receipt.get("status_code", -1),
                    "send_status": receipt.get("send_status", -1),
                    "check_code": receipt.get("check_code", -1),
                    "tips": receipt.get("tips", ""),
                    "trace_id": receipt.get("trace_id", ""),
                    "target_name": nickname,
                    "avatar_matched": matched_avatar,
                }
            else:
                try:
                    cleared = not editor.inner_text().replace("\u200b", "").strip()
                except Exception:
                    cleared = False
                if not cleared:
                    raise BrowserSendError(
                        "browser_receipt_timeout",
                        "点击发送后既没有回执，输入框也没有清空",
                    )
                # 输入框清空说明 UI 已提交；回执不可见时不伪造 status_code。
                result = {
                    "ok": True,
                    "via": "browser",
                    "delivery": "editor_cleared",
                    "body_replaced": bool(rewrite),
                    "server_message_id": 0,
                    "status_code": -1,
                    "send_status": -1,
                    "check_code": -1,
                    "tips": "",
                    "trace_id": "",
                    "target_name": nickname,
                    "avatar_matched": matched_avatar,
                    "confirmed": False,
                }

            if result["ok"]:
                logger.info(
                    "浏览器私信已提交 conversation_id={} target={} delivery={} server_message_id={} trace_id={}",
                    conversation_id, nickname, result["delivery"],
                    result["server_message_id"] or "-", result["trace_id"] or "-",
                )
            else:
                logger.error(
                    "浏览器私信未投递 conversation_id={} target={} status_code={} send_status={} check_code={} tips={}",
                    conversation_id, nickname, result["status_code"],
                    result["send_status"], result["check_code"], result["tips"] or "-",
                )
            return result
        finally:
            if cdp is not None:
                try:
                    cdp.send("Fetch.disable")
                except Exception:
                    pass
                try:
                    cdp.detach()
                except Exception:
                    pass
            try:
                page.remove_listener("response", on_response)
                page.remove_listener("request", on_request)
            except Exception:
                pass

    # ── 页面操作 ─────────────────────────────────────────────
    @staticmethod
    def _install_body_rewriter(context: Any, page: Any, rewrite: dict,
                               seen: dict) -> Any:
        """在 CDP Fetch 层改写浏览器发起的 message/send body。

        只替换 ``content`` / ``mentioned_users`` / ``ref_msg_info``，
        浏览器自己的 UA、屏幕、referer、ticket、identity_security_token
        全部保留：2026-12-14 实测整包重建（Windows 指纹）会 8610，
        只改这些内容字段才和浏览器一致。

        ``a_bogus`` 只签 URL、不包含 body，所以签名仍然有效。
        """
        from dy_apis.douyin_api import DouyinAPI

        try:
            cdp = context.new_cdp_session(page)
            cdp.send("Fetch.enable", {
                "patterns": [{"urlPattern": "*v1/message/send*",
                              "requestStage": "Request"}],
            })
        except Exception as exc:
            raise BrowserSendError(
                "browser_net_unavailable", f"CDP Fetch 不可用: {exc}"
            ) from exc

        def on_paused(params: dict) -> None:
            request = params.get("request") or {}
            request_id = params.get("requestId")
            if not request_id:
                return
            try:
                if request.get("method") == "OPTIONS":
                    # CORS 预检要放行，真正的 POST 才有机会被改写。
                    cdp.send("Fetch.continueRequest", {"requestId": request_id})
                    return
                if seen["value"]:
                    # 同一次发送里若页面重试，避免重复投递。
                    cdp.send("Fetch.failRequest", {
                        "requestId": request_id, "errorReason": "Aborted",
                    })
                    return
                seen["value"] = True
                entries = request.get("postDataEntries") or []
                raw = b"".join(
                    base64.b64decode(entry.get("bytes", "")) for entry in entries
                )
                if not raw:
                    raise ValueError("message/send 没有 postData")
                new_raw = DouyinAPI.rewrite_send_payload(
                    raw,
                    content=rewrite.get("content"),
                    mentioned_users=rewrite.get("mentioned_users"),
                    ref_msg_info=rewrite.get("ref_msg_info"),
                    message_type=rewrite.get("message_type"),
                )
                cdp.send("Fetch.continueRequest", {
                    "requestId": request_id,
                    "postData": base64.b64encode(new_raw).decode(),
                })
            except Exception as exc:
                logger.error("浏览器网络层改写 body 失败，已中止请求: {}", exc)
                try:
                    cdp.send("Fetch.failRequest", {
                        "requestId": request_id, "errorReason": "Aborted",
                    })
                except Exception:
                    pass

        cdp.on("Fetch.requestPaused", on_paused)
        return cdp

    @staticmethod
    def _install_cookies(page: Any, context: Any, cookies: dict[str, str]) -> None:
        """把 .env 的 Cookie 注入当前 profile；domain 失败时退回 url。"""
        try:
            page.goto(HOME_URL, wait_until="domcontentloaded", timeout=30_000)
        except Exception:
            pass
        for name, value in (cookies or {}).items():
            if not name or value is None:
                continue
            specs = [
                {"name": name, "value": str(value), "domain": ".douyin.com",
                 "path": "/", "secure": True, "sameSite": "Lax"},
                {"name": name, "value": str(value), "url": HOME_URL,
                 "path": "/", "secure": True, "sameSite": "Lax"},
            ]
            for spec in specs:
                try:
                    context.add_cookies([spec])
                    break
                except Exception:
                    continue

    @staticmethod
    def _is_login_wall(page: Any) -> bool:
        for text in ("扫码登录", "密码登录", "验证码登录"):
            try:
                if page.get_by_text(text, exact=True).count() > 0:
                    return True
            except Exception:
                continue
        return False

    @staticmethod
    def _wait_for_target_info(page: Any, user_info: dict, target_uid: str) -> None:
        deadline = time.time() + TARGET_INFO_TIMEOUT_MS / 1000
        while time.time() < deadline:
            if target_uid in user_info and user_info[target_uid].get("nickname"):
                return
            try:
                page.wait_for_timeout(200)
            except Exception:
                return

    def _find_and_open_conversation(
        self, page: Any, nickname: str, avatar: str, conversation_type: int
    ) -> tuple[Any, bool]:
        """先匹配最近会话；找不到再用搜索框，返回 (item, 头像是否精确匹配)。"""
        item, matched = self._find_in_recent(page, nickname, avatar)
        if item is not None:
            # 点标题比点整行更接近真实用户操作；整行点击在部分版本会走另一条
            # 打开会话的路径，发送请求不会出现在当前 page 的 network 事件里。
            title = item.locator(".conversationConversationItemtitle").first
            if title.count() > 0:
                title.click()
            else:
                item.click()
            return item, matched

        item, matched = self._find_in_search(page, nickname, avatar)
        if item is not None:
            button = item.locator(".SearchPanelitemchat_btn").first
            if button.count() > 0:
                button.click()
            else:
                item.click()
            return item, matched

        raise BrowserSendError(
            "browser_target_not_found",
            f"网页端最近会话和搜索都没有找到 {nickname!r}",
        )

    def _find_in_recent(self, page: Any, nickname: str, avatar: str) -> tuple[Any, bool]:
        items = page.locator(".conversationConversationItemwrapper")
        candidates = []
        avatar_key = _avatar_key(avatar)
        for index in range(items.count()):
            item = items.nth(index)
            title = _text_of(item.locator(".conversationConversationItemtitle").first)
            if title != nickname:
                continue
            image = item.locator("img").first
            src = image.get_attribute("src") if image.count() else ""
            if avatar_key and _avatar_key(src or "") == avatar_key:
                return item, True
            candidates.append(item)
        if len(candidates) == 1:
            return candidates[0], False
        if len(candidates) > 1:
            raise BrowserSendError(
                "browser_target_ambiguous",
                f"最近会话里有 {len(candidates)} 个同名 {nickname!r}，无法确认是哪一个",
            )
        return None, False

    def _find_in_search(self, page: Any, nickname: str, avatar: str) -> tuple[Any, bool]:
        try:
            box = page.get_by_role("textbox", name="搜索").first
            box.click()
            box.fill(nickname)
            page.wait_for_timeout(2_000)
        except Exception:
            return None, False

        items = page.locator(".SearchPanelitembox")
        candidates = []
        avatar_key = _avatar_key(avatar)
        for index in range(items.count()):
            item = items.nth(index)
            title = _text_of(item.locator(".SearchPanelitemtitle").first)
            if title != nickname:
                continue
            image = item.locator("img").first
            src = image.get_attribute("src") if image.count() else ""
            if avatar_key and _avatar_key(src or "") == avatar_key:
                return item, True
            candidates.append(item)
        if len(candidates) == 1:
            return candidates[0], False
        if len(candidates) > 1:
            raise BrowserSendError(
                "browser_target_ambiguous",
                f"搜索结果里有 {len(candidates)} 个同名 {nickname!r}，无法确认是哪一个",
            )
        return None, False


# ── 进程内单例 ───────────────────────────────────────────────
_sender: DouyinBrowserSender | None = None
_sender_lock = threading.Lock()


def get_browser_sender(config: Any) -> DouyinBrowserSender:
    """按当前配置取浏览器发送器；配置变了会关闭旧实例。"""
    global _sender
    profile = str(getattr(config, "im_browser_profile", "") or "")
    if not profile:
        profile = str(Path(__file__).resolve().parent.parent / "datas" / "browser_profile")
    profile_path = Path(profile)
    if not profile_path.is_absolute():
        profile_path = Path(__file__).resolve().parent.parent / profile_path
    headless = bool(getattr(config, "im_browser_headless", True))
    channel = str(getattr(config, "im_browser_channel", "chrome") or "chrome")
    timeout = int(getattr(config, "im_browser_timeout", 120) or 120)
    idle = int(getattr(config, "im_browser_idle", IDLE_CLOSE_SECONDS) or IDLE_CLOSE_SECONDS)
    key = (str(profile_path), headless, channel, timeout, idle)
    with _sender_lock:
        if _sender is None or getattr(_sender, "_key", None) != key:
            if _sender is not None:
                _sender.close()
            _sender = DouyinBrowserSender(
                profile_dir=profile_path, headless=headless,
                channel=channel, timeout=timeout, idle_seconds=idle,
            )
            _sender._key = key  # type: ignore[attr-defined]
        return _sender


def reset_browser_sender() -> None:
    """测试/配置热更新用：关闭并丢弃单例。"""
    global _sender
    with _sender_lock:
        if _sender is not None:
            _sender.close()
        _sender = None


def _login_cli() -> int:
    """打开有头浏览器让用户扫码登录，登录成功或超时后退出。"""
    import argparse
    import sys

    parser = argparse.ArgumentParser(description="抖音私信浏览器兜底登录")
    parser.add_argument("--profile", default=str(
        Path(__file__).resolve().parent.parent / "datas" / "browser_profile"
    ))
    parser.add_argument("--timeout", type=int, default=180,
                        help="等待扫码登录的秒数，默认 180")
    args = parser.parse_args()

    try:
        from patchright.sync_api import sync_playwright
    except Exception as exc:
        print(f"Patchright 未安装: {exc}", file=sys.stderr)
        return 2

    profile = Path(args.profile)
    profile.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=str(profile), channel="chrome", headless=False,
            args=["--disable-blink-features=AutomationControlled"],
            viewport={"width": 1440, "height": 900},
        )
        page = context.pages[0] if context.pages else context.new_page()
        page.goto(CHAT_URL, wait_until="domcontentloaded", timeout=60_000)
        print("请在弹出的 Chrome 里扫码/登录抖音；登录成功后会自动退出。")
        deadline = time.time() + max(30, args.timeout)
        ok = False
        while time.time() < deadline:
            if page.locator(".conversationConversationItemwrapper").count() > 0:
                ok = True
                break
            page.wait_for_timeout(1000)
        if ok:
            print(f"登录成功，profile 已保存到 {profile}")
            context.close()
            return 0
        print("等待登录超时；可以重新运行本命令。", file=sys.stderr)
        context.close()
        return 1


if __name__ == "__main__":
    raise SystemExit(_login_cli())
