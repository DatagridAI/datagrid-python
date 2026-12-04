# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["DataSharingOptIn"]


class DataSharingOptIn(BaseModel):
    consent: Optional[bool] = None
    """The user's own data-sharing choice. `null` until the user answers."""

    effective_consent: Optional[bool] = None
    """Whether the user's feedback is shared after administrator settings apply.

    `false` when an account or teamspace administrator disabled data sharing,
    whatever `consent` is.
    """

    object: Literal["data_sharing_opt_in"]

    reason: Literal["disabled_by_administrator", "user_preference"]
    """The setting that determined `effective_consent`."""
