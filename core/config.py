from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    openai_api_key: str = ""
    redis_url: str = "redis://localhost:6379/0"
    db_user: str = "root"
    db_password: str = ""
    db_host: str = "localhost"
    db_name: str = "interview_booking"
    chat_history_limit: int = 10
    chat_ttl_seconds: int = 86_400
    booking_state_ttl_seconds: int = 3_600
    openai_chat_model: str = "gpt-4.1-mini"
    openai_embedding_model: str = "text-embedding-3-small"
    rag_top_k: int = 3

    @property
    def sqlalchemy_database_uri(self) -> str:
        return (
            f"mysql+pymysql://{self.db_user}:"
            f"{self.db_password}@{self.db_host}/{self.db_name}"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()
