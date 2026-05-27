from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Carga variables de entorno desde el archivo .env."""

    MONGO_URI: str = "mongodb://localhost:27017"
    MONGO_DB_NAME: str = "app_citas"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
