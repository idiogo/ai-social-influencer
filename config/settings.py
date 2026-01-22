"""Configuration settings for AI Social Influencer."""

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )

    # API Keys
    anthropic_api_key: str = ""
    openai_api_key: str = ""
    heygen_api_key: str = ""
    did_api_key: str = ""
    synthesia_api_key: str = ""
    elevenlabs_api_key: str = ""
    elevenlabs_voice_id: str = ""

    # Cloud Storage
    aws_access_key_id: str = ""
    aws_secret_access_key: str = ""
    aws_s3_bucket: str = ""

    # YouTube
    youtube_client_id: str = ""
    youtube_client_secret: str = ""

    # Project Settings
    output_dir: Path = Path("output")
    max_video_length: int = 180  # seconds
    video_resolution: str = "1080p"
    default_language: str = "pt-BR"

    # Scheduling
    enable_scheduling: bool = False
    schedule_time: str = "09:00"
    schedule_timezone: str = "America/Sao_Paulo"

    # Service Selection
    llm_provider: str = "anthropic"  # anthropic, openai
    avatar_provider: str = "did"  # heygen, did, synthesia
    tts_provider: str = "elevenlabs"  # elevenlabs, google, azure

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Ensure output directories exist
        self.output_dir.mkdir(exist_ok=True)
        (self.output_dir / "videos").mkdir(exist_ok=True)
        (self.output_dir / "audio").mkdir(exist_ok=True)
        (self.output_dir / "graphics").mkdir(exist_ok=True)
        (self.output_dir / "scripts").mkdir(exist_ok=True)


# Global settings instance
settings = Settings()
