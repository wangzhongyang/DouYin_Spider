from types import SimpleNamespace

from mcp_server.tools import im as im_tools
from mcp_server.im_browser import _avatar_key


class FakeAuth:
    cookie = {"sessionid": "s"}
    uid = 2511699079608468

    def get_uid(self):
        return self.uid


def test_message_check_failure_only_for_unambiguous_receipts():
    assert im_tools._is_message_check_failure(
        {"status_code": 8610, "send_status": 3, "server_message_id": 0}
    )
    assert im_tools._is_message_check_failure(
        {"status_code": 8611, "send_status": 3, "server_message_id": 0}
    )
    # 成功、其它错误、或已有 server_message_id 都不能触发兜底
    assert not im_tools._is_message_check_failure(
        {"status_code": 0, "send_status": 0, "server_message_id": 123}
    )
    assert not im_tools._is_message_check_failure(
        {"status_code": 7911, "send_status": 3, "server_message_id": 0}
    )
    assert not im_tools._is_message_check_failure(
        {"status_code": 8610, "send_status": 3, "server_message_id": 456}
    )


def test_peer_uid_from_single_conversation():
    assert im_tools._peer_uid("0:1:53127236531:2511699079608468") == "53127236531"
    assert im_tools._peer_uid("7710946258684363323") == ""
    assert im_tools._peer_uid("") == ""


def test_avatar_key_ignores_size_and_query():
    a = "https://p3.douyinpic.com/img/aweme-avatar/abc~c5_168x168.webp?x=1"
    b = "https://p3.douyinpic.com/aweme/100x100/aweme-avatar/abc.jpeg?x=2"
    assert _avatar_key(a) == _avatar_key(b) == "aweme-avatar/abc"


def test_im_send_text_uses_browser_when_8610(monkeypatch):
    auth = FakeAuth()
    monkeypatch.setattr(im_tools, "douyin_auth", lambda: auth)
    monkeypatch.setattr(
        im_tools.DouyinAPI, "open_conversation_with_user",
        lambda _auth, target: (53127236531, "0:1:53127236531:2511699079608468", 753, "ticket"),
    )
    monkeypatch.setattr(
        im_tools.DouyinAPI, "build_text_content",
        lambda text, **_kwargs: ({"text": text}, [], None),
    )
    monkeypatch.setattr(
        im_tools.DouyinAPI, "send_msg_detail",
        lambda *_args, **_kwargs: (
            False,
            {"status_code": 8610, "send_status": 3, "check_code": 2,
             "server_message_id": 0, "tips": ""},
            {},
        ),
    )
    monkeypatch.setattr(
        im_tools, "_browser_fallback_config",
        lambda: SimpleNamespace(im_browser_fallback=True),
    )
    captured = {}

    def fake_browser(config, auth_, **kwargs):
        captured.update(kwargs)
        return {"ok": True, "via": "browser", "server_message_id": 123}

    monkeypatch.setattr(im_tools, "_browser_send", fake_browser)

    result = im_tools.im_send_text("53127236531", text="hello")

    assert result["ok"] is True
    assert result["via"] == "browser"
    assert captured["target_uid"] == "53127236531"
    assert captured["conversation_id"] == "0:1:53127236531:2511699079608468"
    assert captured["conversation_type"] == 1
    assert captured["text"] == "hello"


def test_im_send_text_skips_browser_for_mentions(monkeypatch):
    auth = FakeAuth()
    monkeypatch.setattr(im_tools, "douyin_auth", lambda: auth)
    monkeypatch.setattr(
        im_tools.DouyinAPI, "open_conversation_with_user",
        lambda _auth, target: (53127236531, "0:1:53127236531:2511699079608468", 753, "ticket"),
    )
    monkeypatch.setattr(
        im_tools.DouyinAPI, "build_text_content",
        lambda text, **_kwargs: ({"text": text}, [53127236531], None),
    )
    monkeypatch.setattr(
        im_tools.DouyinAPI, "send_msg_detail",
        lambda *_args, **_kwargs: (
            False,
            {"status_code": 8610, "send_status": 3, "check_code": 2,
             "server_message_id": 0, "tips": ""},
            {},
        ),
    )
    monkeypatch.setattr(
        im_tools, "_browser_fallback_config",
        lambda: SimpleNamespace(im_browser_fallback=True),
    )
    called = []
    monkeypatch.setattr(im_tools, "_browser_send", lambda *a, **k: called.append(k))

    result = im_tools.im_send_text(
        "53127236531", text="hello", mentions=[{"uid": "1", "name": "x"}]
    )

    assert result["ok"] is False
    assert result["browser_fallback"] == "skipped_rich_message"
    assert not called


def test_im_send_text_to_group_uses_group_name(monkeypatch):
    auth = FakeAuth()
    monkeypatch.setattr(im_tools, "douyin_auth", lambda: auth)
    monkeypatch.setattr(
        im_tools.DouyinAPI, "build_text_content",
        lambda text, **_kwargs: ({"text": text}, [], None),
    )
    monkeypatch.setattr(
        im_tools.DouyinAPI, "resolve_conversation_ticket",
        lambda *_args, **_kwargs: "ticket",
    )
    monkeypatch.setattr(
        im_tools.DouyinAPI, "send_msg_detail",
        lambda *_args, **_kwargs: (
            False,
            {"status_code": 8611, "send_status": 3, "check_code": 2,
             "server_message_id": 0, "tips": ""},
            {},
        ),
    )
    monkeypatch.setattr(im_tools, "_group_name", lambda _auth, _cid: "测试群")
    monkeypatch.setattr(
        im_tools, "_browser_fallback_config",
        lambda: SimpleNamespace(im_browser_fallback=True),
    )
    captured = {}
    monkeypatch.setattr(
        im_tools, "_browser_send",
        lambda config, auth_, **kwargs: captured.update(kwargs) or {"ok": True, "via": "browser"},
    )

    result = im_tools.im_send_text_to_conversation(
        "7710946258684363323", "7710946258684363323", text="hi",
        conversation_type=2,
    )

    assert result["ok"] is True
    assert captured["conversation_type"] == 2
    assert captured["target_name"] == "测试群"
    assert captured["target_uid"] == ""


def test_browser_send_confirms_from_im_event(monkeypatch):
    import mcp_server.im_browser as browser_mod
    import mcp_server.im_manager as manager_mod

    class FakeSender:
        def send_text(self, **_kwargs):
            return {"ok": True, "via": "browser", "delivery": "editor_cleared",
                    "server_message_id": 0}

    class FakeManager:
        def last_seq(self):
            return 10

        def events(self, after_seq=0, limit=50, wait_seconds=0):
            assert after_seq == 10
            return {"events": [{
                "seq": 11, "type": 7, "uid": 2511699079608468,
                "conversation_id": "0:1:53127236531:2511699079608468",
                "text": "hello", "server_message_id": "999",
            }]}

    monkeypatch.setattr(browser_mod, "get_browser_sender", lambda _config: FakeSender())
    monkeypatch.setattr(manager_mod, "get_manager", lambda: FakeManager())

    result = im_tools._browser_send(
        SimpleNamespace(im_browser_fallback=True), FakeAuth(), text="hello",
        conversation_id="0:1:53127236531:2511699079608468",
    )

    assert result["ok"] is True
    assert result["confirmed"] is True
    assert result["server_message_id"] == "999"
    assert result["delivery"] == "im_event"
