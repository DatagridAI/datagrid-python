# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["RewriteResponse", "Credits"]


class Credits(BaseModel):
    """Credit consumption for this rewrite.

    `null` when the model reports no token usage for the call.
    """

    consumed: float
    """The number of credits consumed by the operation."""


class RewriteResponse(BaseModel):
    credits: Optional[Credits] = None
    """Credit consumption for this rewrite.

    `null` when the model reports no token usage for the call.
    """

    rewritten_text: str
    """The rewritten text."""
