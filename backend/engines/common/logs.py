"""
日志处理,使用loguru
"""
from contextlib import contextmanager
from pathlib import Path
from loguru import logger

from backend.engines.contract.settings import get_settings

@contextmanager   # 使该方法具备进入和退出函数
def route_logs_by_role(role:str):
    """根据角色，进行日志处理"""
    settings = get_settings()
    log_dir = Path(settings.LOG_DIR)

    # 使用with的目的是资源管理
    with logger.contextualize(role=role):

        handler_id = logger.add(
            str(log_dir / f"{role}.log"),
            format="{time:YYYY-MM-DD HH:mm:ss} | {level} | [{extra[role]}] {name} - {message}",
            level="INFO",
            encoding="utf-8",
            rotation="1 MB",
            filter=lambda record: record["extra"].get("role") == role,
        )

        try:
            yield
        finally:
            logger.remove(handler_id)


if __name__ == "__main__":
    with route_logs_by_role("insight"):
        logger.info("开始私域研究")