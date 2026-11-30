
import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Load variables from the project's .env file
load_dotenv()


@dataclass(frozen=True)
class Settings:
    google_api_key: str
    gemini_model: str
    fallback_model: str
    app_env: str
    log_level: str
    max_retries: int
    request_timeout: int


def load_settings() -> Settings:
    """Load and validate application configuration."""

    api_key = os.getenv("GOOGLE_API_KEY", "").strip()

    if not api_key or api_key == "YOUR_GEMINI_API_KEY_HERE":
        raise ValueError(
            "GOOGLE_API_KEY is missing. "
            "Configure it in your .env file."
        )

    max_retries = int(os.getenv("MAX_RETRIES", "3"))
    request_timeout = int(os.getenv("REQUEST_TIMEOUT", "60"))

    if not 1 <= max_retries <= 5:
        raise ValueError("MAX_RETRIES must be between 1 and 5.")

    if request_timeout < 5:
        raise ValueError("REQUEST_TIMEOUT must be at least 5 seconds.")

    return Settings(
        google_api_key=api_key,
        gemini_model=os.getenv(
            "GEMINI_MODEL", "gemini-3.8-flash"
        ),
        fallback_model=os.getenv(
            "GEMINI_FALLBACK_MODEL",
            "gemini-3.5-flash-lite",
        ),
        app_env=os.getenv("APP_ENV", "development"),
        log_level=os.getenv("LOG_LEVEL", "INFO"),
        max_retries=max_retries,
        request_timeout=request_timeout,
    )
