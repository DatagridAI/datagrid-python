# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["AgenticAutomationUpdateEventParams"]


class AgenticAutomationUpdateEventParams(TypedDict, total=False):
    description: Optional[str]
    """Free-text description. Send `null` to clear it."""

    enabled: bool
    """Whether the automation is active.

    Changing it is not supported yet and returns 422; send the current value or
    leave it out.
    """

    name: str
    """Human-readable name for the automation. Cannot be cleared."""

    run_conditions: Optional[str]
    """Free-text conditions an event must meet. Send `null` to clear it."""

    trigger_event: str
    """The event to run on, in the form `resource:event`."""
