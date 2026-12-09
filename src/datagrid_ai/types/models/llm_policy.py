# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["LlmPolicy"]


class LlmPolicy(BaseModel):
    """The LLM providers disabled for the teamspace's company."""

    disabled_providers: List[Literal["google", "anthropic", "openAI", "amazon", "xAI", "cohere"]]
    """Providers whose LLMs must not be offered.

    Each value matches `provider_id` on `Model` exactly and covers that provider's
    models on every serving platform, so `anthropic` covers Anthropic models served
    through AWS Bedrock too. Applies to `llm` models only; `agent` models are not
    covered.
    """

    object: Literal["llm_policy"]
    """The object type, which is always `llm_policy`."""
