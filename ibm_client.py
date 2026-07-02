"""
ibm_client.py — Thin wrapper around the IBM watsonx.ai Python SDK.

Uses the ibm-watsonx-ai package (IBM Cloud Lite compatible).
Exposes a single `generate(prompt)` function consumed by agent tools.
"""

from __future__ import annotations

import logging
from functools import lru_cache
from typing import Optional

from ibm_watsonx_ai import APIClient, Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams

from config import cfg

logger = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def _get_model() -> ModelInference:
    """
    Create and cache a watsonx.ai ModelInference client.
    Uses IBM Granite 3.1 8B Instruct (available on the Lite free tier).
    """
    credentials = Credentials(
        url=cfg.IBM_WATSONX_URL,
        api_key=cfg.IBM_API_KEY,
    )
    client = APIClient(credentials)

    model = ModelInference(
        model_id=cfg.GRANITE_MODEL_ID,
        api_client=client,
        project_id=cfg.IBM_PROJECT_ID,
        params={
            GenParams.MAX_NEW_TOKENS: cfg.MAX_NEW_TOKENS,
            GenParams.TEMPERATURE: cfg.TEMPERATURE,
            GenParams.TOP_P: cfg.TOP_P,
            GenParams.REPETITION_PENALTY: cfg.REPETITION_PENALTY,
        },
    )
    logger.info("watsonx.ai ModelInference client initialised (%s)", cfg.GRANITE_MODEL_ID)
    return model


def generate(prompt: str, max_tokens: Optional[int] = None) -> str:
    """
    Send a prompt to IBM Granite and return the generated text.

    Args:
        prompt:     Full prompt string (system + user context already formatted).
        max_tokens: Override max new tokens for this single call.

    Returns:
        Generated text as a string.
    """
    model = _get_model()

    override_params: dict = {}
    if max_tokens is not None:
        override_params[GenParams.MAX_NEW_TOKENS] = max_tokens

    try:
        response = model.generate_text(prompt=prompt, params=override_params or None)
        # The SDK returns the generated string directly from generate_text()
        return response.strip()
    except Exception as exc:
        logger.error("IBM Granite generation error: %s", exc)
        raise RuntimeError(f"IBM Granite API error: {exc}") from exc
