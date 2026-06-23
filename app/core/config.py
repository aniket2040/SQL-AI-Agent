from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

ENV_FILE = BASE_DIR / ".env"

class Settings(BaseSettings):
    # PostgreSQL
    DATABASE_URL: str

    # Azure
    PHI_4_REASONING_API_VERSION : str
    AZURE_PHI_4_REASONING_ENDPOINT : str
    AZURE_PHI_4_REASONING_API_KEY : str
    PHI_4_REASONING_DEPLOYMENT_NAME : str

    # Gemini
    GOOGLE_API_KEY : str

    DEBUG: bool = False

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        extra="ignore"
    )

settings = Settings()