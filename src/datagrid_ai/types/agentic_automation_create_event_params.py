# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["AgenticAutomationCreateEventParams"]


class AgenticAutomationCreateEventParams(TypedDict, total=False):
    agent_id: Required[str]
    """The ID of the agent this automation runs."""

    application_id: Required[str]
    """The connector that sends the event."""

    name: Required[str]
    """Human-readable name for the automation."""

    trigger_event: Required[str]
    """The event to run on, in the form `resource:event`."""

    description: Optional[str]
    """Optional free-text description of what this automation does."""

    enabled: Optional[bool]
    """Whether the automation is active.

    When `true`, the app webhook is registered during this request. When `false`, no
    webhook is registered and the automation is saved paused. Defaults to `true`
    when omitted or null.
    """

    output_channel_id: Optional[str]
    """Optional additional delivery address."""

    output_channel_type: Optional[str]
    """Optional additional delivery transport."""

    run_conditions: Optional[str]
    """Optional free-text conditions an event must meet before the agent runs."""
