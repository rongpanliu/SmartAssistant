import os
from typing import Any

from dotenv import set_key

from backend.engines.contract.settings import get_settings, ENV_FILE, reload_setting

ALLOWED_CONFIG_KEYS = [
    "DB_HOST", "DB_PORT", "DB_USER", "DB_NAME",
    "INSIGHT_AGENT_API_KEY", "INSIGHT_AGENT_BASE_URL", "INSIGHT_AGENT_MODEL_NAME", "INSIGHT_AGENT_MODEL_PROVIDER",
    "MEDIA_AGENT_API_KEY", "MEDIA_AGENT_BASE_URL", "MEDIA_AGENT_MODEL_NAME", "MEDIA_AGENT_MODEL_PROVIDER",
    "REPORT_ENGINE_API_KEY", "REPORT_ENGINE_BASE_URL", "REPORT_ENGINE_MODEL_NAME", "REPORT_ENGINE_MODEL_PROVIDER",
    "HOST_AGENT_API_KEY", "HOST_AGENT_BASE_URL", "HOST_AGENT_MODEL_NAME", "HOST_AGENT_MODEL_PROVIDER",
    "ANSPIRE_API_KEY", "ANSPIRE_BASE_URL"
]

class SystemService:

    def get_config(self):
        setting = get_settings()

        result:dict[str,Any] = {}
        for key in ALLOWED_CONFIG_KEYS:
            text = getattr(setting, key,None)
            value = " " if text is None else text

            if key.endswith("_API_KEY"):
                value = f"********{value[-4:0]}"
            result[key] = value

        return result

    def update_config(self,config_info:dict[str,Any]):

        unknow_keys = [key for key in config_info.keys() if key not in ALLOWED_CONFIG_KEYS]
        if unknow_keys:
            raise ValueError(f"unknow_keys{unknow_keys}")


        for key,value in config_info.items():
            set_key(ENV_FILE,key,value,quote_mode="never")
            os.environ[key] = value

        reload_setting()





