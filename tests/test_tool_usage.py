from mcp_server.tool_usage import aggregate, parse_logs, percentile


def test_parse_logs_and_aggregate(tmp_path):
    log = tmp_path / "mcp-2026-12-09.log"
    log.write_text(
        "2026-12-09 10:00:00.000 | INFO | x - Processing request of type CallToolRequest\n"
        "2026-12-09 10:00:00.100 | INFO | x - tool_call name=feed category=user "
        "ok=1 ms=120 client=c1\n"
        "2026-12-09 10:00:01.000 | INFO | x - Processing request of type CallToolRequest\n"
        "2026-12-09 10:00:01.100 | WARNING | x - tool_call name=digg_work "
        "category=interactions ok=0 ms=30 client=c1 error=ToolError: nope\n"
        "2026-12-09 10:00:02.000 | INFO | x - tool_call name=feed category=user "
        "ok=1 ms=300 client=c2\n",
        encoding="utf-8",
    )

    calls, totals = parse_logs([log])
    assert totals == {"2026-12-09": 2}
    assert [c["name"] for c in calls] == ["feed", "digg_work", "feed"]
    assert [c["ok"] for c in calls] == [True, False, True]
    assert [c["ms"] for c in calls] == [120, 30, 300]

    by_category, by_name = aggregate(calls)
    assert len(by_category["user"]) == 2
    assert len(by_category["interactions"]) == 1
    assert len(by_name["feed"]) == 2
    assert by_name["digg_work"][0]["ok"] is False


def test_percentile():
    assert percentile([], 0.95) == 0
    assert percentile([10], 0.95) == 10
    assert percentile([1, 2, 3, 4, 5], 0.95) == 5
    assert percentile([5, 1, 3, 2, 4], 0.5) == 3


def test_result_failed_marks_business_failure():
    """im_send_text 收到 8610 时返回 {"ok": False}，不能算成功。"""
    from mcp_server.tools._common import result_failed

    assert result_failed({"ok": False, "to": "1"}) is True
    assert result_failed({"ok": True}) is False
    assert result_failed({"conversation_id": "x"}) is False
    assert result_failed([("ok", False)]) is False
    assert result_failed(None) is False
