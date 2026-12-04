# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["LlmPolicy"]


class LlmPolicy(BaseModel):
    """The LLM providers disabled for the teamspace's company."""

    disabled_providers: List[str]
    """
    Providers whose models must not be offered, matching the `provider` value on
    `Model`, e.g. `Anthropic`.
    """

    object: Literal["llm_policy"]
    """The object type, which is always `llm_policy`."""
