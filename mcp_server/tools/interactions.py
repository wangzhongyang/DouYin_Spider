"""写操作：点赞、评论（含图片表情）、收藏夹增删改。

全部是 ``DouyinAPI`` 现成方法的包装；写接口在服务端受 scope + 频率限制约束。
"""
from __future__ import annotations

from dy_apis.douyin_api import DouyinAPI

from ._common import _sanitize_error, douyin_auth, write_tool


@write_tool
def digg_work(aweme_id: str, digg_type: str = "1") -> dict:
    """给作品点赞 / 取消点赞。

    Args:
        aweme_id: 作品 ID 或作品链接。
        digg_type: "1" 点赞（默认）, "0" 取消点赞。
    """
    return {"ok": bool(DouyinAPI.digg(douyin_auth(), aweme_id, digg_type))}


@write_tool
def publish_comment(
    aweme_id: str,
    content: str = "",
    reply_id: str = "",
    sticker: dict | None = None,
    text_extra: list[dict] | None = None,
) -> dict:
    """发布评论或回复（支持图片表情评论、支持 @ 提及）。

    Args:
        aweme_id: 作品 ID 或作品链接。
        content: 评论文本；发纯表情评论时传空字符串。
        reply_id: 回复某条评论时填它的 comment id；发一级评论留空。
        sticker: 表情对象（可直接用 list_comment_stickers 返回的某一项，
            需要 id_str 与 animate_url.uri）。
        text_extra: @ 提及列表，字段与 PC Web 一致：
            [{"user_id": "1994962122842643",
              "sec_uid": "MS4wLjABAAAA...",
              "type": 0, "start": 0, "end": 3}]
            start/end 是 content 里 "@昵称" 的字符区间（左闭右开，与 Python 切片一致）；
            content 必须同时包含这段 "@昵称" 文本，否则服务端会丢弃该提及。
    """
    # 只在真的传了 mentions 时才带这个字段，保持原有调用形态不变
    kwargs = {"text_extra": text_extra} if text_extra else {}
    return DouyinAPI.publish_comment(douyin_auth(), aweme_id, content, reply_id, sticker, **kwargs)


@write_tool
def collect_work(aweme_id: str, action: str = "1") -> dict:
    """收藏 / 取消收藏作品。

    Args:
        aweme_id: 作品 ID 或作品链接。
        action: "1" 收藏（默认）, "0" 取消收藏。
    """
    return DouyinAPI.collect_aweme(douyin_auth(), aweme_id, action)


@write_tool
def move_collect(aweme_id: str, collect_name: str, collect_id: str) -> dict:
    """把作品移动到另一个收藏夹。

    Args:
        aweme_id: 作品 ID 或作品链接。
        collect_name: 目标收藏夹名称。
        collect_id: 目标收藏夹 ID。
    """
    return DouyinAPI.move_collect_aweme(douyin_auth(), aweme_id, collect_name, collect_id)


@write_tool
def remove_collect(aweme_id: str, collect_name: str, collect_id: str) -> dict:
    """从指定收藏夹移除作品。

    Args:
        aweme_id: 作品 ID 或作品链接。
        collect_name: 收藏夹名称。
        collect_id: 收藏夹 ID。
    """
    return DouyinAPI.remove_collect_aweme(douyin_auth(), aweme_id, collect_name, collect_id)


@write_tool
def feed_report_watch(
    aweme_id: str,
    author_id: str = "",
    pre_item_id: str = "",
    aweme_type: int = 0,
    play: bool = True,
    history: bool = True,
    impression: bool = True,
) -> dict:
    """上报“这条推荐视频已经刷到/播放”，让推荐流知道你看过了。

    PC Web 每切换一条视频会同时发三个请求，这里按同样的顺序上报：
    曝光（homepage/impression）→ 播放量 +1（aweme/stats, play_delta=1）
    → 观看历史（history/write）。只调 feed 不调这个工具时，抖音侧没有
    “已看过”信号，隔一段时间可能再次推荐同一条视频。

    Args:
        aweme_id: feed 返回的 ``aweme_list[].aweme_id``。
        author_id: 作者的 uid（``aweme_list[].author.uid``）；不传会再查一次作品详情。
        pre_item_id: 上一条视频的 aweme_id（可选，用于历史记录顺序）。
        aweme_type: 作品类型，视频为 0。
        play: 是否上报播放量 +1。
        history: 是否写入观看历史。
        impression: 是否上报曝光。
    """
    auth = douyin_auth()
    aweme_id = str(aweme_id)
    author_id = str(author_id or "")
    if history and not author_id:
        detail = DouyinAPI.get_work_info(
            auth, f"https://www.douyin.com/video/{aweme_id}",
        )
        aweme = (detail or {}).get("aweme_detail") or {}
        author = aweme.get("author") or {}
        author_id = str(author.get("uid") or aweme.get("author_user_id") or "")
        aweme_type = int(aweme.get("aweme_type") or aweme_type)
        if not author_id:
            raise ValueError("拿不到作者 uid，请显式传 author_id")
    result: dict = {"aweme_id": aweme_id, "author_id": author_id, "ok": True}

    def run(name: str, fn) -> None:
        """单个上报失败不影响另外两个，结果里保留各自的状态/错误。"""
        try:
            result[name] = fn()
        except Exception as exc:
            result[name] = {"error": _sanitize_error(exc)}
        value = result[name] if isinstance(result[name], dict) else {}
        if "error" in value or value.get("status_code") != 0:
            result["ok"] = False

    if impression:
        run("impression", lambda: DouyinAPI.report_homepage_impression(auth, aweme_id))
    if play:
        run("play", lambda: DouyinAPI.report_aweme_play(
            auth, aweme_id, aweme_type=aweme_type,
        ))
    if history:
        run("history", lambda: DouyinAPI.report_aweme_history(
            auth, aweme_id, author_id, pre_item_id=pre_item_id,
        ))
    return result
