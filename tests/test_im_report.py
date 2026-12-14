"""私信 consistency action report 的单元测试。"""
from __future__ import annotations

import base64
import hashlib
import json
from types import SimpleNamespace

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from builder.im_report import build_action_report_body
from dy_apis.douyin_api import DouyinAPI

ACCESS_KEY = "VZcz8scZJMw3EQmQ5vvVoxPXiodEysQx"
UID = 2511699079608468


def _decrypt(body: bytes, access_key: str = ACCESS_KEY, uid: int = UID) -> list[dict]:
    payload = json.loads(body)
    raw = base64.b64decode(payload["payload"])
    key = hashlib.md5(f"{access_key}#{uid}".encode()).hexdigest().encode()
    plaintext = AESGCM(key).decrypt(raw[:12], raw[12:], None)
    return json.loads(plaintext)


def test_build_action_report_body_contains_registered_client_id():
    content = {"aweType": 700, "type": 0, "richTextInfos": [], "text": "hello"}
    body = build_action_report_body(
        uid=UID,
        conversation_id="0:1:53127236531:2511699079608468",
        conversation_short_id=7531349477538447872,
        client_message_id="11111111-2222-4333-8444-555555555555",
        content=content,
        message_type=7,
        access_key=ACCESS_KEY,
        action_time_ms=1797265970833,
    )
    actions = _decrypt(body)
    assert actions == [{
        "action_time": 1797265970833,
        "action_type": "send_message",
        "action_params": {
            "conv_id": "0:1:53127236531:2511699079608468",
            "conv_short_id": "7531349477538447872",
            "client_msg_id": "11111111-2222-4333-8444-555555555555",
            "content_md5": hashlib.md5(
                json.dumps(content, ensure_ascii=False, separators=(",", ":")).encode()
            ).hexdigest(),
            "msg_type": 7,
        },
    }]


def test_send_im_action_report_builds_browser_like_request(monkeypatch):
    captured: dict = {}

    def fake_post(url, **kwargs):
        captured["url"] = url
        captured.update(kwargs)
        return SimpleNamespace(status_code=200, content=b'{"extra":{}}')

    monkeypatch.setattr("dy_apis.douyin_api.requests.post", fake_post)
    auth = SimpleNamespace(
        cookie={"s_v_web_id": "verify_x"},
        get_uid=lambda: UID,
    )
    DouyinAPI._send_im_action_report(
        auth,
        conversation_id="c1",
        conversation_short_id=42,
        client_message_id="cid-1",
        content={"text": "hi"},
        message_type=7,
    )
    assert captured["url"] == (
        "https://www.douyin.com/aweme/v1/im/consistency/action/report"
    )
    assert captured["params"]["verifyFp"] == "verify_x"
    assert captured["params"]["fp"] == "verify_x"
    assert captured["params"]["a_bogus"]
    assert captured["headers"]["content-type"] == "application/json"
    assert captured["headers"]["x-secsdk-csrf-token"] == "DOWNGRADE"
    assert captured["cookies"] == auth.cookie
    action = _decrypt(captured["data"])[0]
    assert action["action_params"]["client_msg_id"] == "cid-1"
