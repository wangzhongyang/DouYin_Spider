"""MCP 工具调用统计：解析 ``logs/mcp-*.log`` 里的 ``tool_call`` 日志。

新版本每次工具调用都会打一行（不含参数内容）：

    ... | INFO | mcp_server.tools._common:_log_tool_call:... - tool_call
        name=feed category=user ok=1 ms=523 client=...

用法::

    python -m mcp_server.tool_usage
    python -m mcp_server.tool_usage --date 2026-12-09
    python -m mcp_server.tool_usage --log-dir logs --top 20
"""
from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# 旧日志只有 "Processing request of type CallToolRequest"，没有工具名；
# 这里单独计数，用来提示“总量有多少、其中多少能归因”。
REQUEST_RE = re.compile(r"Processing request of type CallToolRequest")
TOOL_RE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}).*?"
    r"tool_call name=(?P<name>\S+) category=(?P<category>\S+) "
    r"ok=(?P<ok>[01]) ms=(?P<ms>\d+) client=(?P<client>\S*)"
)


def parse_logs(paths: list[Path]) -> tuple[list[dict], dict[str, int]]:
    """返回 (可归因的工具调用, 每天的 CallToolRequest 总数)。"""
    calls: list[dict] = []
    totals: dict[str, int] = defaultdict(int)
    for path in paths:
        with path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if REQUEST_RE.search(line):
                    totals[line[:10]] += 1
                match = TOOL_RE.match(line)
                if match:
                    item = match.groupdict()
                    item["ok"] = item["ok"] == "1"
                    item["ms"] = int(item["ms"])
                    calls.append(item)
    return calls, dict(totals)


def percentile(values: list[int], q: float) -> int:
    if not values:
        return 0
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, int(round(q * (len(ordered) - 1))))]


def aggregate(calls: list[dict]) -> tuple[dict[str, list[dict]], dict[str, list[dict]]]:
    by_category: dict[str, list[dict]] = defaultdict(list)
    by_name: dict[str, list[dict]] = defaultdict(list)
    for call in calls:
        by_category[call["category"]].append(call)
        by_name[call["name"]].append(call)
    return by_category, by_name


def _pct(part: int, total: int) -> str:
    return f"{part * 100 / total:.1f}%" if total else "0.0%"


def _table(headers: list[str], rows: list[list[str]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join(["---"] * len(headers)) + "|",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(lines)


def _registry() -> dict[str, str]:
    """当前注册表：工具名 -> 分类（模块名）。"""
    from mcp_server.tools import load_all
    from mcp_server.tools._common import TOOLS

    load_all()
    return {
        spec.name: spec.fn.__module__.rsplit(".", 1)[-1]
        for spec in TOOLS
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="按分类/工具统计 MCP 调用次数")
    parser.add_argument("--log-dir", default=str(PROJECT_ROOT / "logs"))
    parser.add_argument("--date", help="只统计某一天，格式 YYYY-MM-DD")
    parser.add_argument("--top", type=int, default=0, help="只显示调用最多的 N 个工具")
    parser.add_argument("--no-registry", action="store_true", help="不加载工具清单（跳过未调用列表）")
    args = parser.parse_args(argv)

    paths = sorted(Path(args.log_dir).glob("mcp-*.log"))
    if args.date:
        paths = [p for p in paths if args.date in p.name]
    if not paths:
        print(f"找不到日志：{args.log_dir}/mcp-*.log")
        return 1

    calls, totals = parse_logs(paths)
    if args.date:
        calls = [c for c in calls if c["date"] == args.date]
    total_requests = sum(totals.values())
    named = len(calls)
    failed = sum(1 for c in calls if not c["ok"])

    print(f"日志文件：{len(paths)} 个")
    if totals:
        days = ", ".join(f"{d}={n}" for d, n in sorted(totals.items()))
        print(f"CallToolRequest 总数：{total_requests}（{days}）")
    print(f"可归因调用：{named}，失败：{failed}，未归因：{max(0, total_requests - named)}")
    if not named:
        print()
        print("没有 tool_call 记录：旧版本日志只记 CallToolRequest，不记工具名。")
        print("新版本上线后的调用才会出现 name/category/ok/ms/client。")
        return 0

    by_category, by_name = aggregate(calls)

    print("\n## 分类")
    rows = []
    for category, items in sorted(by_category.items(), key=lambda kv: -len(kv[1])):
        bad = sum(1 for c in items if not c["ok"])
        avg = sum(c["ms"] for c in items) // len(items)
        rows.append([category, str(len(items)), str(bad), _pct(len(items), named), f"{avg}ms"])
    print(_table(["分类", "调用", "失败", "占比", "平均耗时"], rows))

    print("\n## 工具")
    ordered = sorted(by_name.items(), key=lambda kv: -len(kv[1]))
    if args.top > 0:
        ordered = ordered[: args.top]
    rows = []
    for name, items in ordered:
        times = [c["ms"] for c in items]
        bad = sum(1 for c in items if not c["ok"])
        rows.append([
            name, items[0]["category"], str(len(items)), str(bad),
            f"{sum(times) // len(times)}ms", f"{percentile(times, 0.95)}ms",
        ])
    print(_table(["工具", "分类", "调用", "失败", "平均", "P95"], rows))

    if not args.no_registry:
        try:
            registry = _registry()
        except Exception as exc:  # 注册表加载失败不影响已有统计
            print(f"\n（跳过未调用列表：{type(exc).__name__}: {exc}）")
        else:
            unused = sorted(set(registry) - set(by_name))
            print(f"\n## 未调用工具（{len(unused)}/{len(registry)}）")
            for name in unused:
                print(f"- {name} [{registry[name]}]")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
