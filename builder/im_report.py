"""抖音 PC IM 发送前的 consistency action report。

2026-12-15 实测：浏览器在每条 ``message/send`` 之前都会先请求
``/aweme/v1/im/consistency/action/report``，把本次 ``client_message_id``
登记到服务端。只抓一条 send 请求原样回放时能成功，是因为浏览器已经先
把同一个 client_message_id report 过了；如果换一个新的 client_message_id
却不先 report，即使 send 的 URL / headers / body 其他字节完全一致，
服务端也会返回 ``8610 / send_status=3``。

report 的加密参数来自页面 action manager：
- 32 字节 key = ``md5(access_key + "#" + uid)`` 的 ASCII 十六进制串
- AES-GCM，12 字节随机 IV
- payload = base64(iv + ciphertext + tag)
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import time
from typing import Any

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# 页面 actionManager 构造函数里写死的 accessKey（2026-12-15 页面实录）。
# 抖音前端改版后如果 report 被拒，可用 DY_IM_REPORT_ACCESS_KEY 覆盖。
DEFAULT_ACCESS_KEY = "VZcz8scZJMw3EQmQ5vvVoxPXiodEysQx"


def _access_key() -> str:
    return os.getenv("DY_IM_REPORT_ACCESS_KEY") or DEFAULT_ACCESS_KEY


def _encode_content(content: Any) -> bytes:
    if isinstance(content, (dict, list, tuple)):
        text = json.dumps(content, ensure_ascii=False, separators=(",", ":"))
    else:
        text = str(content)
    return text.encode("utf-8")


def build_action_report_body(
    *,
    uid: str | int,
    conversation_id: str,
    conversation_short_id: int | str,
    client_message_id: str,
    content: Any,
    message_type: int,
    access_key: str | None = None,
    action_time_ms: int | None = None,
) -> bytes:
    encoded_content = _encode_content(content)
    action = {
        "action_time": int(time.time() * 1000)
        if action_time_ms is None
        else int(action_time_ms),
        "action_type": "send_message",
        "action_params": {
            "conv_id": str(conversation_id),
            "conv_short_id": str(conversation_short_id),
            "client_msg_id": str(client_message_id),
            "content_md5": hashlib.md5(encoded_content).hexdigest(),
            "msg_type": int(message_type),
        },
    }
    plaintext = json.dumps(
        [action], ensure_ascii=False, separators=(",", ":")
    ).encode("utf-8")
    key_material = str(access_key or _access_key())
    key = hashlib.md5(
        f"{key_material}#{uid}".encode("utf-8")
    ).hexdigest().encode("ascii")
    iv = os.urandom(12)
    encrypted = AESGCM(key).encrypt(iv, plaintext, None)
    return json.dumps(
        {
            "access_key": key_material,
            "payload": base64.b64encode(iv + encrypted).decode("ascii"),
        },
        ensure_ascii=False,
        separators=(",", ":"),
    ).encode("utf-8")
