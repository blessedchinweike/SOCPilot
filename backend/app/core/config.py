from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str
    ENVIRONMENT: str

    DATABASE_URL: str

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # ==========================
    # AI Configuration
    # ==========================

    AI_PROVIDER: str = "ollama"

    OLLAMA_HOST: str = "http://localhost:11434"

    OLLAMA_MODEL: str = "llama3.2:3b"

    OLLAMA_EMBEDDING_MODEL: str = "nomic-embed-text"

    # ==========================
    # Wazuh Configuration
    # ==========================

    WAZUH_INDEXER_URL: str = "https://localhost:9200"

    WAZUH_INDEXER_USERNAME: str = "admin"

    WAZUH_INDEXER_PASSWORD: str = "szYk9b+viPpf7BPacMtRxt1W250enJ1+"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()