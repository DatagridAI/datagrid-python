# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel
from ..identity_procore import IdentityProcore

__all__ = ["Teamspace"]


class Teamspace(BaseModel):
    id: str

    account_id: str
    """The ID of the account the teamspace belongs to."""

    cloud_provider: Literal["aws", "gcp"]
    """Cloud provider for this teamspace.

    Determines storage platform (S3/GCS) and AI model providers (Bedrock/Vertex).
    Immutable after creation. Defaults to `gcp`.
    """

    access: Optional[Literal["open", "closed"]] = None
    """Open teamspaces allow all organization members to join without admin approval.

    Access for users who join this way is limited to conversations with agents in
    this teamspace.

    Closed teamspaces require admin approval to join.
    """

    created_at: Optional[datetime] = None
    """The ISO string for when the teamspace was created."""

    name: Optional[str] = None
    """The name of the teamspace"""

    procore: Optional[IdentityProcore] = None
    """The Procore company and project the teamspace is bound to.

    Returned only when retrieving a single teamspace, and omitted when the
    teamspace's account is not linked to a Procore company.
    """
