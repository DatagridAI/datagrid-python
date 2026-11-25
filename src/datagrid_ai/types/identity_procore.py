# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["IdentityProcore"]


class IdentityProcore(BaseModel):
    company_id: str
    """The Procore company ID the current teamspace's account is linked to."""

    company_name: str
    """The name of the linked Procore company, as stored in Datagrid."""

    project_id: Optional[str] = None
    """The Procore project ID the current teamspace is bound to.

    Omitted when the teamspace is not project-scoped.
    """

    project_name: Optional[str] = None
    """
    The name of the Procore project the current teamspace is bound to, as stored in
    Datagrid. Omitted when `project_id` is omitted or no name is stored.
    """

    zone: Optional[str] = None
    """The Procore zone the company lives in. Omitted when unknown."""
