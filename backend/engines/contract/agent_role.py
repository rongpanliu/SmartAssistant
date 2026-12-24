from dataclasses import dataclass
from typing import Literal

RoleKey = Literal["insight", "media", "host", "report"]


@dataclass(slots=True)
class RoleInfo:
    display_name: str  # 显示名称
    config_prefix: str  # 配置前缀

ROLE_INFOS:dict[RoleKey, RoleInfo] = {
    "insight": RoleInfo(display_name="私域检索智能体专家", config_prefix="INSIGHT_AGENT"),
    "media": RoleInfo(display_name="公域检索智能体专家", config_prefix="MEDIA_AGENT"),
    "host": RoleInfo(display_name="研判智能体专家", config_prefix="HOST_AGENT"),
    "report": RoleInfo(display_name="报告引擎智能体专家", config_prefix="REPORT_ENGINE"),

}