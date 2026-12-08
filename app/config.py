from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "CI/CD Deployment Management Platform"
    database_url: str = "sqlite:///./cicd_platform.db"
    app_secret: str = "local-development-secret"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
