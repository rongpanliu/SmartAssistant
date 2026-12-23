from typing import Dict, Any

from pydantic import BaseModel, Field, RootModel, field_validator


class ConfigResponse(BaseModel):
    config:Dict[str,Any] = Field(default_factory=dict)


class ConfigUpdateRequest(RootModel):

    @field_validator("root")
    @classmethod
    def not_empty(cls,value:dict[str,Any])->dict[str,Any]:
        if not value:
            raise ValueError('Config value cannot be empty')
        return value


