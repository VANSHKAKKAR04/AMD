from typing import Optional
from pydantic import HttpUrl
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    env: str = "development"
    port: int = 8000

    # URLs are optional so users can rely on defaults or use mocks/proxies
    MISTRAL_API_URL: Optional[HttpUrl] = "https://api.mistral.example/v1/generate"
    MISTRAL_API_KEY: str

    GEMINI_API_URL: Optional[HttpUrl] = "https://api.gemini.example/v1/judge"
    GEMINI_API_KEY: str

    # default timeout for external calls
    HTTP_TIMEOUT: int = 20

    model_config = {"env_file": ".env"}


settings = Settings()
