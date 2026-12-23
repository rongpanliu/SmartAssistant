from fastapi import APIRouter

from backend.app.dependencies import SystemServiceDep
from backend.app.schemas.system_schema import ConfigResponse, ConfigUpdateRequest

router = APIRouter(prefix="/api/config", tags=["系统配置"])



@router.get("/",response_model=ConfigResponse)
def get_config(service:SystemServiceDep):

    config = service.get_config()

    return ConfigResponse(
        config=config,
    )


@router.post("/")
def get_config(request:ConfigUpdateRequest,service:SystemServiceDep):

    service.update_config(request.root)



