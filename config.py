"""
config.py — Centralised configuration for IBM Cloud / watsonx.ai connections.
Reads from environment variables (populated via .env in development).
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # ── IBM Cloud credentials ────────────────────────────────────────────────
    IBM_API_KEY: str = os.getenv("IBM_API_KEY", "")
    IBM_PROJECT_ID: str = os.getenv("IBM_PROJECT_ID", "")
    IBM_WATSONX_URL: str = os.getenv(
        "IBM_WATSONX_URL", "https://us-south.ml.cloud.ibm.com"
    )

    # ── Model ────────────────────────────────────────────────────────────────
    # IBM Granite 3.1 8B Instruct — available on the IBM Cloud Lite (free) tier
    GRANITE_MODEL_ID: str = os.getenv(
        "GRANITE_MODEL_ID", "ibm/granite-3-1-8b-instruct"
    )

    # ── Generation parameters ────────────────────────────────────────────────
    MAX_NEW_TOKENS: int = 1024
    TEMPERATURE: float = 0.3          # lower = more deterministic / factual
    TOP_P: float = 0.9
    REPETITION_PENALTY: float = 1.1

    # ── App ──────────────────────────────────────────────────────────────────
    FLASK_ENV: str = os.getenv("FLASK_ENV", "production")
    FLASK_PORT: int = int(os.getenv("FLASK_PORT", "5000"))
    CORS_ORIGINS: str = os.getenv("CORS_ORIGINS", "*")

    def validate(self) -> None:
        """Raise ValueError if required IBM credentials are missing."""
        if not self.IBM_API_KEY:
            raise ValueError("IBM_API_KEY is not set. Check your .env file.")
        if not self.IBM_PROJECT_ID:
            raise ValueError("IBM_PROJECT_ID is not set. Check your .env file.")


# Singleton used across the application
cfg = Config()
