# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

import builtins
from typing import Dict, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["AppEventAgenticAutomation", "AppEvent"]


class AppEvent(BaseModel):
    application_id: str
    """The connector that sends the event."""

    expires_at: Optional[datetime] = None
    """When the app webhook expires, if it does."""

    external_subscription_id: Optional[str] = None
    """The app's ID for the registered webhook.

    Null when the automation was saved paused.
    """

    run_conditions: Optional[str] = None
    """Conditions an event must meet before the agent runs."""

    source_metadata: Optional[Dict[str, object]] = None
    """
    App-specific details about the registered webhook, such as the Procore company
    and project.
    """

    source_scope: str
    """The scope the app registered the webhook for.

    Empty when no webhook is registered.
    """

    trigger_event: str
    """The event the automation runs on."""


class AppEventAgenticAutomation(BaseModel):
    id: str
    """Unique identifier for the automation."""

    agent_id: str
    """The ID of the agent this automation runs."""

    app_event: AppEvent

    created_at: datetime
    """ISO 8601 timestamp of when the automation was created."""

    creator_user_id: str
    """The user who created the automation."""

    description: Optional[str] = None
    """Free-text description of what this automation does."""

    enabled: bool
    """Whether the automation is active."""

    kind: Literal["app_event"]
    """What the automation is. `app_event` for an app-event automation."""

    last_run_at: Optional[datetime] = None
    """ISO 8601 timestamp of the latest run. Null until the automation has run."""

    last_updated_by_id: str
    """The user who last updated the automation."""

    name: str
    """Human-readable name of the automation."""

    object: Literal["agentic_automation"]
    """The object type, always 'agentic_automation'."""

    output_channel_id: Optional[str] = None
    """Additional delivery address, when one is stored."""

    output_channel_type: Optional[str] = None
    """Additional delivery transport, when one is stored."""

    scheduled: Optional[builtins.object] = None
    """Scheduled fields. Always null for an app-event automation."""

    updated_at: datetime
    """ISO 8601 timestamp of the last modification."""
