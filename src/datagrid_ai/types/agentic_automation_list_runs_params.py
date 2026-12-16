# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, TypedDict

__all__ = ["AgenticAutomationListRunsParams"]


class AgenticAutomationListRunsParams(TypedDict, total=False):
    after: str
    """A cursor to use in pagination.

    `after` is an object ID that defines your place in the list. For example, if you
    make a list request and receive 100 objects, ending with `obj_foo`, your
    subsequent call can include `after=obj_foo` to fetch the next page of the list.
    """

    agent_id: str
    """The ID of the agent whose runs to list."""

    before: str
    """A cursor to use in pagination.

    `before` is an object ID that defines your place in the list. For example, if
    you make a list request and receive 100 objects, starting with `obj_bar`, your
    subsequent call can include `before=obj_bar` to fetch the previous page of the
    list.
    """

    invocation: List[Literal["automatic", "manual", "test"]]
    """Keep only runs that started this way.

    A comma-separated list, for example `automatic,manual` to leave out test runs.
    All runs appear when omitted.
    """

    limit: int
    """The limit on the number of objects to return, ranging between 1 and 100."""

    resource_id: str
    """The id of the record, for example the Submittal's id, as a string.

    Keeps only app-event runs on records with this id. Add `resource_type` if ids
    can repeat across kinds.
    """

    resource_type: str
    """The kind of record, for example `Submittals`.

    Keeps only app-event runs on records of this kind.
    """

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
    """Keep only runs in this status."""

    type: Literal["scheduled", "app_event"]
    """
    Keep only runs of this kind: `scheduled` for runs started by a schedule,
    `app_event` for runs started by an app event.
    """
