"""负责任务的分发"""
from typing import Callable, Awaitable

from backend.engines.common.llm import LLMClient
from backend.engines.common.logs import route_logs_by_role
from backend.engines.common.report import get_report_dir
from backend.engines.common.research_tasks import research_task_manager
from backend.engines.contract.agent_role import RoleKey
from backend.engines.insight_agent.agent import invoke_insight_agent
from backend.engines.media_agent.agent import invoke_media_agent

#,之前表示函数的参数个数与类型;,之后返回值类型 返回一个可等待的类型。
# task_id,query,role,大模型客户端，日志目录
AgentHandler = Callable[
    [
        str,
        str,
        RoleKey,
        LLMClient,
        str,
    ],
    Awaitable[None],
]


class ResearchAgentOrchestrator:

    def __init__(self) -> None:
        self._agent_handlers: dict[RoleKey, AgentHandler] = {
            "insight": invoke_insight_agent,
            "media": invoke_media_agent,
        }


    def dispatch_tasks(self, task_id: str, query: str) -> None:
        # """分派 Insight 与 Media 研究智能体的后台任务。"""
        for agent_role in self._agent_handlers.keys():
            research_task_manager.submit_task(self.execute_research_task(task_id, query, agent_role))


    async def execute_research_task(self, task_id: str, query: str, role: RoleKey):
        with route_logs_by_role(role):

           llm_client =  LLMClient.from_role(role)
           output_dir = get_report_dir(task_id, role)

           self._agent_handlers[role](
               task_id,
               query,
               role,
               llm_client,
               output_dir,
           )


