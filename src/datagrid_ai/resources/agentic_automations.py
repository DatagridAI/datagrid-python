# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, List, Optional, cast
from typing_extensions import Literal

import httpx

from ..types import (
    agentic_automation_list_runs_params,
    agentic_automation_create_event_params,
    agentic_automation_update_event_params,
    agentic_automation_create_scheduled_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncCursorIDPage, AsyncCursorIDPage
from .._base_client import AsyncPaginator, make_request_options
from ..types.agentic_automation import AgenticAutomation
from ..types.agentic_automation_run import AgenticAutomationRun
from ..types.any_agentic_automation import AnyAgenticAutomation
from ..types.app_event_agentic_automation import AppEventAgenticAutomation

__all__ = ["AgenticAutomationsResource", "AsyncAgenticAutomationsResource"]


class AgenticAutomationsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AgenticAutomationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#accessing-raw-response-data-eg-headers
        """
        return AgenticAutomationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgenticAutomationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#with_streaming_response
        """
        return AgenticAutomationsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AnyAgenticAutomation:
        """Get one agentic automation by its ID.

        The response has the same shape that
        creating the automation returns, with its current values: `last_run_at` is the
        automation's latest run (null until it has run). A scheduled automation has
        `kind` set to `scheduled` and `app_event` set to null; an app-event automation
        has `kind` set to `app_event` and `scheduled` set to null.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return cast(
            AnyAgenticAutomation,
            self._get(
                path_template("/agentic-automations/{id}", id=id),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, AnyAgenticAutomation
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Delete an automation.

        It stops running and leaves the lists, but its run history
        stays readable. For an app-event automation, the app's webhook is removed first.
        If the app cannot remove it, nothing is deleted and the call returns 502. Retry
        the delete. Deleting a scheduled automation needs the delete permission on
        navigation items. Deleting an app-event automation also needs the manage
        automations permission. Only Procore app-event automations can be deleted.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/agentic-automations/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def create_event(
        self,
        *,
        agent_id: str,
        application_id: str,
        name: str,
        trigger_event: str,
        description: Optional[str] | Omit = omit,
        enabled: Optional[bool] | Omit = omit,
        output_channel_id: Optional[str] | Omit = omit,
        output_channel_type: Optional[str] | Omit = omit,
        run_conditions: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppEventAgenticAutomation:
        """Create an automation that runs an agent when an event happens in a connected
        app.

        When `enabled` is `true`, the webhook for the app is registered before the
        automation is saved. If the save fails, the webhook is removed again. `agent_id`
        is the ID of the agent and is in the body. The caller needs the manage
        automations permission.

        Args:
          agent_id: The ID of the agent this automation runs.

          application_id: The connector that sends the event.

          name: Human-readable name for the automation.

          trigger_event: The event to run on, in the form `resource:event`.

          description: Optional free-text description of what this automation does.

          enabled: Whether the automation is active. When `true`, the app webhook is registered
              during this request. When `false`, no webhook is registered and the automation
              is saved paused. Defaults to `true` when omitted or null.

          output_channel_id: Optional additional delivery address.

          output_channel_type: Optional additional delivery transport.

          run_conditions: Optional free-text conditions an event must meet before the agent runs.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/agentic-automations/event",
            body=maybe_transform(
                {
                    "agent_id": agent_id,
                    "application_id": application_id,
                    "name": name,
                    "trigger_event": trigger_event,
                    "description": description,
                    "enabled": enabled,
                    "output_channel_id": output_channel_id,
                    "output_channel_type": output_channel_type,
                    "run_conditions": run_conditions,
                },
                agentic_automation_create_event_params.AgenticAutomationCreateEventParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppEventAgenticAutomation,
        )

    def create_scheduled(
        self,
        *,
        agent_id: str,
        cron: str,
        name: str,
        description: Optional[str] | Omit = omit,
        enabled: Optional[bool] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgenticAutomation:
        """Create a scheduled automation for an agent.

        The automation fires on the given
        cron schedule and runs the agent. `agent_id` is in the body. Schedules must fire
        at most once every 15 minutes.

        Args:
          agent_id: The ID of the agent this automation runs.

          cron: Five-field cron expression (minute hour day month day-of-week) controlling when
              the automation fires. Seconds are not supported. The schedule must fire at most
              once every 15 minutes.

          name: Human-readable name for the automation.

          description: Optional free-text description of what this automation does.

          enabled: Whether the automation should be active immediately after creation. Defaults to
              `true` when omitted or null.

          timezone: IANA timezone identifier in which `cron` is interpreted. Defaults to `"UTC"`
              when omitted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/agentic-automations/scheduled",
            body=maybe_transform(
                {
                    "agent_id": agent_id,
                    "cron": cron,
                    "name": name,
                    "description": description,
                    "enabled": enabled,
                    "timezone": timezone,
                },
                agentic_automation_create_scheduled_params.AgenticAutomationCreateScheduledParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgenticAutomation,
        )

    def list_runs(
        self,
        *,
        after: str | Omit = omit,
        agent_id: str | Omit = omit,
        before: str | Omit = omit,
        invocation: List[Literal["automatic", "manual", "test"]] | Omit = omit,
        limit: int | Omit = omit,
        resource_id: str | Omit = omit,
        resource_type: str | Omit = omit,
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
        | Omit = omit,
        type: Literal["scheduled", "app_event"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorIDPage[AgenticAutomationRun]:
        """List runs of agentic automations, newest first.

        With no filters, the list has
        every run in the caller's teamspace. `agent_id` keeps the runs of one agent, and
        an unknown agent gives an empty list. `resource_type` is the kind of record, for
        example `Submittals`, and `resource_id` is the id of the record, as a string;
        either one keeps only app-event runs on matching records. Add `type` to keep
        only scheduled or only app-event runs, `status` to keep one status, and
        `invocation` to keep only some ways a run started, for example
        `automatic,manual` to leave out test runs. All filters can be combined. Page
        with the `id` of the last or first run as `after` / `before`; send both to list
        only the runs between two runs. Each run carries `result` and
        `structured_result`.

        Args:
          after: A cursor to use in pagination. `after` is an object ID that defines your place
              in the list. For example, if you make a list request and receive 100 objects,
              ending with `obj_foo`, your subsequent call can include `after=obj_foo` to fetch
              the next page of the list.

          agent_id: The ID of the agent whose runs to list.

          before: A cursor to use in pagination. `before` is an object ID that defines your place
              in the list. For example, if you make a list request and receive 100 objects,
              starting with `obj_bar`, your subsequent call can include `before=obj_bar` to
              fetch the previous page of the list.

          invocation: Keep only runs that started this way. A comma-separated list, for example
              `automatic,manual` to leave out test runs. All runs appear when omitted.

          limit: The limit on the number of objects to return, ranging between 1 and 100.

          resource_id: The id of the record, for example the Submittal's id, as a string. Keeps only
              app-event runs on records with this id. Add `resource_type` if ids can repeat
              across kinds.

          resource_type: The kind of record, for example `Submittals`. Keeps only app-event runs on
              records of this kind.

          status: Keep only runs in this status.

          type: Keep only runs of this kind: `scheduled` for runs started by a schedule,
              `app_event` for runs started by an app event.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/agentic-automations/runs",
            page=SyncCursorIDPage[AgenticAutomationRun],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "agent_id": agent_id,
                        "before": before,
                        "invocation": invocation,
                        "limit": limit,
                        "resource_id": resource_id,
                        "resource_type": resource_type,
                        "status": status,
                        "type": type,
                    },
                    agentic_automation_list_runs_params.AgenticAutomationListRunsParams,
                ),
            ),
            model=AgenticAutomationRun,
        )

    def retrieve_run(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgenticAutomationRun:
        """Get one run of an agentic automation by its ID.

        Use it to check whether a run
        has finished, how it ended, and what it answered in `result` and
        `structured_result`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/agentic-automations/runs/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgenticAutomationRun,
        )

    def update_event(
        self,
        id: str,
        *,
        description: Optional[str] | Omit = omit,
        enabled: bool | Omit = omit,
        name: str | Omit = omit,
        run_conditions: Optional[str] | Omit = omit,
        trigger_event: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppEventAgenticAutomation:
        """Update an app-event automation's metadata.

        Only the fields you send change. Send
        `null` for `description` or `run_conditions` to clear it. `name` cannot be
        cleared. The app cannot change: `application_id` is not accepted, so create a
        new automation to use another app. Changes that would register or remove the app
        webhook (`enabled` changing, or `trigger_event` changing on an enabled
        automation or one that still has a webhook subscription) are not supported yet
        and return 422. The caller needs the manage automations permission.

        Args:
          description: Free-text description. Send `null` to clear it.

          enabled: Whether the automation is active. Changing it is not supported yet and returns
              422; send the current value or leave it out.

          name: Human-readable name for the automation. Cannot be cleared.

          run_conditions: Free-text conditions an event must meet. Send `null` to clear it.

          trigger_event: The event to run on, in the form `resource:event`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/agentic-automations/event/{id}", id=id),
            body=maybe_transform(
                {
                    "description": description,
                    "enabled": enabled,
                    "name": name,
                    "run_conditions": run_conditions,
                    "trigger_event": trigger_event,
                },
                agentic_automation_update_event_params.AgenticAutomationUpdateEventParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppEventAgenticAutomation,
        )


class AsyncAgenticAutomationsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAgenticAutomationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAgenticAutomationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgenticAutomationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#with_streaming_response
        """
        return AsyncAgenticAutomationsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AnyAgenticAutomation:
        """Get one agentic automation by its ID.

        The response has the same shape that
        creating the automation returns, with its current values: `last_run_at` is the
        automation's latest run (null until it has run). A scheduled automation has
        `kind` set to `scheduled` and `app_event` set to null; an app-event automation
        has `kind` set to `app_event` and `scheduled` set to null.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return cast(
            AnyAgenticAutomation,
            await self._get(
                path_template("/agentic-automations/{id}", id=id),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, AnyAgenticAutomation
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def delete(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Delete an automation.

        It stops running and leaves the lists, but its run history
        stays readable. For an app-event automation, the app's webhook is removed first.
        If the app cannot remove it, nothing is deleted and the call returns 502. Retry
        the delete. Deleting a scheduled automation needs the delete permission on
        navigation items. Deleting an app-event automation also needs the manage
        automations permission. Only Procore app-event automations can be deleted.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/agentic-automations/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def create_event(
        self,
        *,
        agent_id: str,
        application_id: str,
        name: str,
        trigger_event: str,
        description: Optional[str] | Omit = omit,
        enabled: Optional[bool] | Omit = omit,
        output_channel_id: Optional[str] | Omit = omit,
        output_channel_type: Optional[str] | Omit = omit,
        run_conditions: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppEventAgenticAutomation:
        """Create an automation that runs an agent when an event happens in a connected
        app.

        When `enabled` is `true`, the webhook for the app is registered before the
        automation is saved. If the save fails, the webhook is removed again. `agent_id`
        is the ID of the agent and is in the body. The caller needs the manage
        automations permission.

        Args:
          agent_id: The ID of the agent this automation runs.

          application_id: The connector that sends the event.

          name: Human-readable name for the automation.

          trigger_event: The event to run on, in the form `resource:event`.

          description: Optional free-text description of what this automation does.

          enabled: Whether the automation is active. When `true`, the app webhook is registered
              during this request. When `false`, no webhook is registered and the automation
              is saved paused. Defaults to `true` when omitted or null.

          output_channel_id: Optional additional delivery address.

          output_channel_type: Optional additional delivery transport.

          run_conditions: Optional free-text conditions an event must meet before the agent runs.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/agentic-automations/event",
            body=await async_maybe_transform(
                {
                    "agent_id": agent_id,
                    "application_id": application_id,
                    "name": name,
                    "trigger_event": trigger_event,
                    "description": description,
                    "enabled": enabled,
                    "output_channel_id": output_channel_id,
                    "output_channel_type": output_channel_type,
                    "run_conditions": run_conditions,
                },
                agentic_automation_create_event_params.AgenticAutomationCreateEventParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppEventAgenticAutomation,
        )

    async def create_scheduled(
        self,
        *,
        agent_id: str,
        cron: str,
        name: str,
        description: Optional[str] | Omit = omit,
        enabled: Optional[bool] | Omit = omit,
        timezone: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgenticAutomation:
        """Create a scheduled automation for an agent.

        The automation fires on the given
        cron schedule and runs the agent. `agent_id` is in the body. Schedules must fire
        at most once every 15 minutes.

        Args:
          agent_id: The ID of the agent this automation runs.

          cron: Five-field cron expression (minute hour day month day-of-week) controlling when
              the automation fires. Seconds are not supported. The schedule must fire at most
              once every 15 minutes.

          name: Human-readable name for the automation.

          description: Optional free-text description of what this automation does.

          enabled: Whether the automation should be active immediately after creation. Defaults to
              `true` when omitted or null.

          timezone: IANA timezone identifier in which `cron` is interpreted. Defaults to `"UTC"`
              when omitted.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/agentic-automations/scheduled",
            body=await async_maybe_transform(
                {
                    "agent_id": agent_id,
                    "cron": cron,
                    "name": name,
                    "description": description,
                    "enabled": enabled,
                    "timezone": timezone,
                },
                agentic_automation_create_scheduled_params.AgenticAutomationCreateScheduledParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgenticAutomation,
        )

    def list_runs(
        self,
        *,
        after: str | Omit = omit,
        agent_id: str | Omit = omit,
        before: str | Omit = omit,
        invocation: List[Literal["automatic", "manual", "test"]] | Omit = omit,
        limit: int | Omit = omit,
        resource_id: str | Omit = omit,
        resource_type: str | Omit = omit,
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
        | Omit = omit,
        type: Literal["scheduled", "app_event"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AgenticAutomationRun, AsyncCursorIDPage[AgenticAutomationRun]]:
        """List runs of agentic automations, newest first.

        With no filters, the list has
        every run in the caller's teamspace. `agent_id` keeps the runs of one agent, and
        an unknown agent gives an empty list. `resource_type` is the kind of record, for
        example `Submittals`, and `resource_id` is the id of the record, as a string;
        either one keeps only app-event runs on matching records. Add `type` to keep
        only scheduled or only app-event runs, `status` to keep one status, and
        `invocation` to keep only some ways a run started, for example
        `automatic,manual` to leave out test runs. All filters can be combined. Page
        with the `id` of the last or first run as `after` / `before`; send both to list
        only the runs between two runs. Each run carries `result` and
        `structured_result`.

        Args:
          after: A cursor to use in pagination. `after` is an object ID that defines your place
              in the list. For example, if you make a list request and receive 100 objects,
              ending with `obj_foo`, your subsequent call can include `after=obj_foo` to fetch
              the next page of the list.

          agent_id: The ID of the agent whose runs to list.

          before: A cursor to use in pagination. `before` is an object ID that defines your place
              in the list. For example, if you make a list request and receive 100 objects,
              starting with `obj_bar`, your subsequent call can include `before=obj_bar` to
              fetch the previous page of the list.

          invocation: Keep only runs that started this way. A comma-separated list, for example
              `automatic,manual` to leave out test runs. All runs appear when omitted.

          limit: The limit on the number of objects to return, ranging between 1 and 100.

          resource_id: The id of the record, for example the Submittal's id, as a string. Keeps only
              app-event runs on records with this id. Add `resource_type` if ids can repeat
              across kinds.

          resource_type: The kind of record, for example `Submittals`. Keeps only app-event runs on
              records of this kind.

          status: Keep only runs in this status.

          type: Keep only runs of this kind: `scheduled` for runs started by a schedule,
              `app_event` for runs started by an app event.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/agentic-automations/runs",
            page=AsyncCursorIDPage[AgenticAutomationRun],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "agent_id": agent_id,
                        "before": before,
                        "invocation": invocation,
                        "limit": limit,
                        "resource_id": resource_id,
                        "resource_type": resource_type,
                        "status": status,
                        "type": type,
                    },
                    agentic_automation_list_runs_params.AgenticAutomationListRunsParams,
                ),
            ),
            model=AgenticAutomationRun,
        )

    async def retrieve_run(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgenticAutomationRun:
        """Get one run of an agentic automation by its ID.

        Use it to check whether a run
        has finished, how it ended, and what it answered in `result` and
        `structured_result`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/agentic-automations/runs/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgenticAutomationRun,
        )

    async def update_event(
        self,
        id: str,
        *,
        description: Optional[str] | Omit = omit,
        enabled: bool | Omit = omit,
        name: str | Omit = omit,
        run_conditions: Optional[str] | Omit = omit,
        trigger_event: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AppEventAgenticAutomation:
        """Update an app-event automation's metadata.

        Only the fields you send change. Send
        `null` for `description` or `run_conditions` to clear it. `name` cannot be
        cleared. The app cannot change: `application_id` is not accepted, so create a
        new automation to use another app. Changes that would register or remove the app
        webhook (`enabled` changing, or `trigger_event` changing on an enabled
        automation or one that still has a webhook subscription) are not supported yet
        and return 422. The caller needs the manage automations permission.

        Args:
          description: Free-text description. Send `null` to clear it.

          enabled: Whether the automation is active. Changing it is not supported yet and returns
              422; send the current value or leave it out.

          name: Human-readable name for the automation. Cannot be cleared.

          run_conditions: Free-text conditions an event must meet. Send `null` to clear it.

          trigger_event: The event to run on, in the form `resource:event`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/agentic-automations/event/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "description": description,
                    "enabled": enabled,
                    "name": name,
                    "run_conditions": run_conditions,
                    "trigger_event": trigger_event,
                },
                agentic_automation_update_event_params.AgenticAutomationUpdateEventParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AppEventAgenticAutomation,
        )


class AgenticAutomationsResourceWithRawResponse:
    def __init__(self, agentic_automations: AgenticAutomationsResource) -> None:
        self._agentic_automations = agentic_automations

        self.retrieve = to_raw_response_wrapper(
            agentic_automations.retrieve,
        )
        self.delete = to_raw_response_wrapper(
            agentic_automations.delete,
        )
        self.create_event = to_raw_response_wrapper(
            agentic_automations.create_event,
        )
        self.create_scheduled = to_raw_response_wrapper(
            agentic_automations.create_scheduled,
        )
        self.list_runs = to_raw_response_wrapper(
            agentic_automations.list_runs,
        )
        self.retrieve_run = to_raw_response_wrapper(
            agentic_automations.retrieve_run,
        )
        self.update_event = to_raw_response_wrapper(
            agentic_automations.update_event,
        )


class AsyncAgenticAutomationsResourceWithRawResponse:
    def __init__(self, agentic_automations: AsyncAgenticAutomationsResource) -> None:
        self._agentic_automations = agentic_automations

        self.retrieve = async_to_raw_response_wrapper(
            agentic_automations.retrieve,
        )
        self.delete = async_to_raw_response_wrapper(
            agentic_automations.delete,
        )
        self.create_event = async_to_raw_response_wrapper(
            agentic_automations.create_event,
        )
        self.create_scheduled = async_to_raw_response_wrapper(
            agentic_automations.create_scheduled,
        )
        self.list_runs = async_to_raw_response_wrapper(
            agentic_automations.list_runs,
        )
        self.retrieve_run = async_to_raw_response_wrapper(
            agentic_automations.retrieve_run,
        )
        self.update_event = async_to_raw_response_wrapper(
            agentic_automations.update_event,
        )


class AgenticAutomationsResourceWithStreamingResponse:
    def __init__(self, agentic_automations: AgenticAutomationsResource) -> None:
        self._agentic_automations = agentic_automations

        self.retrieve = to_streamed_response_wrapper(
            agentic_automations.retrieve,
        )
        self.delete = to_streamed_response_wrapper(
            agentic_automations.delete,
        )
        self.create_event = to_streamed_response_wrapper(
            agentic_automations.create_event,
        )
        self.create_scheduled = to_streamed_response_wrapper(
            agentic_automations.create_scheduled,
        )
        self.list_runs = to_streamed_response_wrapper(
            agentic_automations.list_runs,
        )
        self.retrieve_run = to_streamed_response_wrapper(
            agentic_automations.retrieve_run,
        )
        self.update_event = to_streamed_response_wrapper(
            agentic_automations.update_event,
        )


class AsyncAgenticAutomationsResourceWithStreamingResponse:
    def __init__(self, agentic_automations: AsyncAgenticAutomationsResource) -> None:
        self._agentic_automations = agentic_automations

        self.retrieve = async_to_streamed_response_wrapper(
            agentic_automations.retrieve,
        )
        self.delete = async_to_streamed_response_wrapper(
            agentic_automations.delete,
        )
        self.create_event = async_to_streamed_response_wrapper(
            agentic_automations.create_event,
        )
        self.create_scheduled = async_to_streamed_response_wrapper(
            agentic_automations.create_scheduled,
        )
        self.list_runs = async_to_streamed_response_wrapper(
            agentic_automations.list_runs,
        )
        self.retrieve_run = async_to_streamed_response_wrapper(
            agentic_automations.retrieve_run,
        )
        self.update_event = async_to_streamed_response_wrapper(
            agentic_automations.update_event,
        )
