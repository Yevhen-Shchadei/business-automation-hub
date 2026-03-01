from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_env: str = "local"
    database_url: str

    class Config:
        env_prefix = ""
        case_sensitive = False


settings = Settings()
