from backend.engines.common.llm import LLMClient
from backend.engines.contract.agent_role import RoleKey


async def invoke_media_agent(
    run_id: str,
    query: str,
    role: RoleKey,
    llm_client: LLMClient,
    output_dir: str,
    progress_callback: ProgressCallback | None = None,
) -> None:
    pass