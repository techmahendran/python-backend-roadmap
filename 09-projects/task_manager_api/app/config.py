from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Task Manager API"
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "task_manager"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
