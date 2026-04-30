from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql://app:app@localhost:5432/city_engineering"
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_base_url: str = "https://api.openai.com/v1"
    openai_embedding_model: str = "text-embedding-3-small"
    openai_embedding_dimensions: int = 1536
    openai_embedding_batch_size: int = 64
    rag_top_k: int = 8
    rag_max_context_chars: int = 12000
    aws_access_key_id: str = ""
    aws_secret_access_key: str = ""
    aws_default_region: str = "us-east-1"
    aws_endpoint_url: str = ""
    aws_s3_bucket_name: str = ""
    ingestion_poll_interval_seconds: int = 3
    cors_allow_origins: str = (
        "http://localhost:5173,"
        "http://localhost:8080,"
        "http://127.0.0.1:5173,"
        "http://127.0.0.1:8080"
    )


settings = Settings()
