# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

import builtins
from typing import Dict, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["AgenticAutomationRun"]


class AgenticAutomationRun(BaseModel):
    id: str
    """Unique identifier for the run."""

    agent_id: str
    """The ID of the agent that ran."""

    agent_name: str
    """Name of the agent that ran."""

    automation_id: str
    """The ID of the automation this run belongs to."""

    automation_name: str
    """Name of the automation this run belongs to."""

    cancelled_at: Optional[datetime] = None
    """ISO 8601 timestamp of when the run was cancelled. Null if it was not."""

    created_at: datetime
    """ISO 8601 timestamp of when the run was created."""

    ended_at: Optional[datetime] = None
    """ISO 8601 timestamp of when the run ended. Null while it is open."""

    failure_reason: Optional[
        Literal[
            "exception",
            "agent_error",
            "no_response",
            "resource_unavailable",
            "user_unavailable",
            "unauthorized",
            "out_of_credits",
            "timed_out",
        ]
    ] = None
    """Why the run did not succeed. Null when it has not failed."""

    invocation: Literal["automatic", "manual", "test"]
    """How the run started.

    `automatic` for a schedule or app event, `manual` for a person running it,
    `test` for a test run.
    """

    object: Literal["agentic_automation_run"]
    """The object type, always 'agentic_automation_run'."""

    output_conversation_id: Optional[str] = None
    """The conversation the run wrote to. Null when the run has none."""

    resource_id: Optional[str] = None
    """The id of that record, as a string. Null for a scheduled run."""

    resource_type: Optional[str] = None
    """The kind of record an app event run was started for, for example `Submittals`.

    Null for a scheduled run.
    """

    result: Optional[str] = None
    """What the agent answered, as text.

    Null unless `status` is `succeeded`, and null once the answer has been deleted.

    Prose, not a rendering: an embedded chart reads as `[Chart: ...]` and a table as
    `[Table: ...]`.
    """

    started_at: Optional[datetime] = None
    """ISO 8601 timestamp of when the run started. Null until it starts."""

    status: Literal[
        "queued",
        "running",
        "succeeded",
        "failed",
        "cancelling",
        "cancelled",
        "awaiting_approval",
        "needs_attention",
        "timed_out",
    ]
    """Where the run is in its life."""

    structured_result: Optional[Dict[str, builtins.object]] = None
    """Whatever the agent stored for the record, as opaque JSON.

    Datagrid does not name or validate its keys, so they are an agreement between
    the agent and its reader, and you cannot sort or filter on one.

    Null when the agent stored nothing, and null when `result` is empty.
    """

    triggered_by_user_id: Optional[str] = None
    """The user who started the run. Null for an automatic run."""

    type: Literal["scheduled", "app_event"]
    """What starts the automation: a schedule or an app event."""
