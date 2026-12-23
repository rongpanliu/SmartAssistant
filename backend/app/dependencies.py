from typing import Annotated
from fastapi import Depends
from backend.app.services.system_service import SystemService



_system_service = SystemService()
def get_system_service() -> SystemService:
    return _system_service
SystemServiceDep = Annotated[SystemService, Depends(get_system_service)]