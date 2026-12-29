from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://pricepilot:pricepilot@localhost:5432/pricepilot"
    app_env: str = "development"
    demo_tenant_id: str = "11111111-1111-1111-1111-111111111111"
    thordata_api_key: str = ""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
