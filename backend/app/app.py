from fastapi import FastAPI

from backend.app.exceptions.exception_handlers import register_exception_handlers
from backend.app.routers.rest import system_router

app = FastAPI(description="舆情分析")


register_exception_handlers(app)

app.include_router(system_router.router)