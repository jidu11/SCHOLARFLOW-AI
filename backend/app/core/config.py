from pydantic_settings import BaseSettings, SettingsConfigDict

# BaseSettings is designed to load configuration from environment variables and environment files.
class Settings(BaseSettings):
    """
    Central application configuration.
    """
    # contain the PostgreSQL connection details.
    DATABASE_URL: str

    # Tells Pydantic how to load configuration.
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()