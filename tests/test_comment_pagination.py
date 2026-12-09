from __future__ import annotations

import pytest

from dy_apis import douyin_api
from mcp_server.tools import user as user_tools


def _page(cids, cursor, has_more=1):
    return {
        "comments": [{"cid": cid, "aweme_id": "1", "reply_comment_total": 0} for cid in cids],
        "cursor": cursor,
        "has_more": has_more,
    }


@pytest.fixture(autouse=True)
def no_comment_pause(monkeypatch):
    monkeypatch.setattr(douyin_api, "COMMENT_PAGE_DELAY", 0)


def test_all_out_comments_stops_at_limit(monkeypatch):
    pages = [
        _page("abcde", 10),
        _page("fghij", 20),
        _page("klmno", 30, has_more=0),
    ]
    calls = []

    def fake(auth, url, cursor, **kwargs):
        calls.append(cursor)
        return pages[len(calls) - 1]

    monkeypatch.setattr(douyin_api.DouyinAPI, "get_work_out_comment", staticmethod(fake))

    out = douyin_api.DouyinAPI.get_work_all_out_comment(None, "url", limit=7)

    assert [c["cid"] for c in out] == list("abcdefg")
    # 第二页已经够 7 条，不能继续请求第三页
    assert calls == ["0", "10"]


def test_all_out_comments_without_limit_fetches_all_pages(monkeypatch):
    pages = [
        _page("ab", 10),
        _page("cd", 20, has_more=0),
    ]
    calls = []

    def fake(auth, url, cursor, **kwargs):
        calls.append(cursor)
        return pages[len(calls) - 1]

    monkeypatch.setattr(douyin_api.DouyinAPI, "get_work_out_comment", staticmethod(fake))

    out = douyin_api.DouyinAPI.get_work_all_out_comment(None, "url")

    assert [c["cid"] for c in out] == list("abcd")
    assert calls == ["0", "10"]


def test_all_out_comments_rejects_missing_cursor(monkeypatch):
    def fake(auth, url, cursor, **kwargs):
        return {"comments": [{"cid": "a"}], "has_more": 1}

    monkeypatch.setattr(douyin_api.DouyinAPI, "get_work_out_comment", staticmethod(fake))

    with pytest.raises(RuntimeError, match="cursor"):
        douyin_api.DouyinAPI.get_work_all_out_comment(None, "url")


def test_all_inner_comments_stops_at_limit(monkeypatch):
    pages = [
        _page("abc", 10),
        _page("def", 20),
    ]
    calls = []

    def fake(auth, comment, cursor, count="5", **kwargs):
        calls.append(cursor)
        return pages[len(calls) - 1]

    monkeypatch.setattr(douyin_api.DouyinAPI, "get_work_inner_comment", staticmethod(fake))

    out = douyin_api.DouyinAPI.get_work_all_inner_comment(
        None, {"cid": "root", "aweme_id": "1"}, limit=4
    )

    assert [c["cid"] for c in out] == list("abcd")
    assert calls == ["0", "10"]


def test_work_comments_passes_limits(monkeypatch):
    captured = {}

    def fake(auth, url, **kwargs):
        captured.update(kwargs)
        return [{"cid": "a"}]

    monkeypatch.setattr(user_tools.DouyinAPI, "get_work_all_comment", staticmethod(fake))
    monkeypatch.setattr(user_tools, "douyin_auth", lambda: None)

    out = user_tools.work_comments(
        "https://www.douyin.com/video/1", limit=10, with_replies=True, reply_limit=20
    )

    assert [c["cid"] for c in out["items"]] == ["a"]
    assert captured == {"limit": 10, "reply_limit": 20}


def test_work_comments_without_replies_uses_out_comment(monkeypatch):
    captured = {}

    def fake(auth, url, **kwargs):
        captured.update(kwargs)
        return [{"cid": "a"}]

    monkeypatch.setattr(user_tools.DouyinAPI, "get_work_all_out_comment", staticmethod(fake))
    monkeypatch.setattr(user_tools, "douyin_auth", lambda: None)

    out = user_tools.work_comments(
        "https://www.douyin.com/video/1", limit=10, with_replies=False
    )

    assert [c["cid"] for c in out["items"]] == ["a"]
    assert captured == {"limit": 10}
