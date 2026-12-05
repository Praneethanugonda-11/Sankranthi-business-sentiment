
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# API configurations
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# Gemini model configuration
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)


def validate_settings():
    """Check whether required API keys are available."""

    missing_keys = []

    if not GOOGLE_API_KEY:
        missing_keys.append("GOOGLE_API_KEY")

    if not TAVILY_API_KEY:
        missing_keys.append("TAVILY_API_KEY")

    if missing_keys:
        raise ValueError(
            "Missing API keys in .env: "
            + ", ".join(missing_keys)
        )

    print("API configuration loaded successfully!")
