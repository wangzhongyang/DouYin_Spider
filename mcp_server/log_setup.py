"""MCP 服务日志：loguru 文件落盘（每天一份，最多保留 3 天）+ uvicorn 转发。

launchd 的 stdout/stderr 重定向没有轮转，长期跑会把 mcp.out/err.log 撑到几十 MB。
这里把应用日志和 uvicorn 的 access/error 日志统一收进项目 ``logs/``：
文件名按天切分，retention 由 loguru 负责。
"""
from __future__ import annotations

import atexit
import logging
import os
import sys
from pathlib import Path

from loguru import logger

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LOG_DIR = PROJECT_ROOT / "logs"
# 每天一份，保留最近三天（需求固定为 3，不额外做配置项）
LOG_RETENTION_DAYS = 3


class _InterceptHandler(logging.Handler):
    """把标准 logging（uvicorn）转到 loguru，统一进文件。"""

    def emit(self, record: logging.LogRecord) -> None:
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno
        frame, depth = logging.currentframe(), 2
        while frame and frame.f_code.co_filename == logging.__file__:
            frame = frame.f_back
            depth += 1
        logger.opt(depth=depth, exception=record.exc_info).log(
            level, record.getMessage()
        )


def configure_logging(level: str = "INFO") -> Path:
    """配置 loguru + uvicorn 日志，返回日志目录。

    需要在 ``uvicorn.run`` 之前调用，并且给 uvicorn 传 ``log_config=None``，
    否则 uvicorn 会用自己的 handler 覆盖这里。
    """
    log_dir = Path(os.getenv("MCP_LOG_DIR") or DEFAULT_LOG_DIR)
    log_dir.mkdir(parents=True, exist_ok=True)

    logger.remove()
    logger.add(
        sys.stderr,
        level=level,
        enqueue=True,
        backtrace=False,
        diagnose=False,
    )
    logger.add(
        log_dir / "mcp-{time:YYYY-MM-DD}.log",
        level=level,
        rotation="00:00",
        retention=f"{LOG_RETENTION_DAYS} days",
        encoding="utf-8",
        enqueue=True,
        backtrace=False,
        diagnose=False,
    )
    # enqueue=True 用后台线程写盘；退出时等队列刷完，避免最后几条日志丢失
    atexit.register(logger.complete)

    handler = _InterceptHandler()
    logging.basicConfig(handlers=[handler], level=0, force=True)
    for name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        uvicorn_logger = logging.getLogger(name)
        uvicorn_logger.handlers = [handler]
        uvicorn_logger.propagate = False
        uvicorn_logger.setLevel(logging.NOTSET)
    return log_dir
