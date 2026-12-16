# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from datagrid_ai import Datagrid, AsyncDatagrid
from tests.utils import assert_matches_type
from datagrid_ai.types import (
    AgenticAutomation,
    AgenticAutomationRun,
    AnyAgenticAutomation,
    AppEventAgenticAutomation,
)
from datagrid_ai.pagination import SyncCursorIDPage, AsyncCursorIDPage

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAgenticAutomations:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_retrieve(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.retrieve(
            "id",
        )
        assert_matches_type(AnyAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Datagrid) -> None:
        response = client.agentic_automations.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = response.parse()
        assert_matches_type(AnyAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Datagrid) -> None:
        with client.agentic_automations.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = response.parse()
            assert_matches_type(AnyAgenticAutomation, agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Datagrid) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.agentic_automations.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_delete(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.delete(
            "id",
        )
        assert agentic_automation is None

    @parametrize
    def test_raw_response_delete(self, client: Datagrid) -> None:
        response = client.agentic_automations.with_raw_response.delete(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = response.parse()
        assert agentic_automation is None

    @parametrize
    def test_streaming_response_delete(self, client: Datagrid) -> None:
        with client.agentic_automations.with_streaming_response.delete(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = response.parse()
            assert agentic_automation is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Datagrid) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.agentic_automations.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_create_event(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.create_event(
            agent_id="agent_id",
            application_id="connector.procore",
            name="name",
            trigger_event="RFIs:create",
        )
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_method_create_event_with_all_params(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.create_event(
            agent_id="agent_id",
            application_id="connector.procore",
            name="name",
            trigger_event="RFIs:create",
            description="description",
            enabled=True,
            output_channel_id="output_channel_id",
            output_channel_type="output_channel_type",
            run_conditions="run_conditions",
        )
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_raw_response_create_event(self, client: Datagrid) -> None:
        response = client.agentic_automations.with_raw_response.create_event(
            agent_id="agent_id",
            application_id="connector.procore",
            name="name",
            trigger_event="RFIs:create",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = response.parse()
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_streaming_response_create_event(self, client: Datagrid) -> None:
        with client.agentic_automations.with_streaming_response.create_event(
            agent_id="agent_id",
            application_id="connector.procore",
            name="name",
            trigger_event="RFIs:create",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = response.parse()
            assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_scheduled(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.create_scheduled(
            agent_id="agent_id",
            cron="0 9 * * 1",
            name="name",
        )
        assert_matches_type(AgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_method_create_scheduled_with_all_params(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.create_scheduled(
            agent_id="agent_id",
            cron="0 9 * * 1",
            name="name",
            description="description",
            enabled=True,
            timezone="America/New_York",
        )
        assert_matches_type(AgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_raw_response_create_scheduled(self, client: Datagrid) -> None:
        response = client.agentic_automations.with_raw_response.create_scheduled(
            agent_id="agent_id",
            cron="0 9 * * 1",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = response.parse()
        assert_matches_type(AgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_streaming_response_create_scheduled(self, client: Datagrid) -> None:
        with client.agentic_automations.with_streaming_response.create_scheduled(
            agent_id="agent_id",
            cron="0 9 * * 1",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = response.parse()
            assert_matches_type(AgenticAutomation, agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_list_runs(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.list_runs()
        assert_matches_type(SyncCursorIDPage[AgenticAutomationRun], agentic_automation, path=["response"])

    @parametrize
    def test_method_list_runs_with_all_params(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.list_runs(
            after="after",
            agent_id="agent_id",
            before="before",
            invocation=["automatic"],
            limit=1,
            resource_id="resource_id",
            resource_type="resource_type",
            status="queued",
            type="scheduled",
        )
        assert_matches_type(SyncCursorIDPage[AgenticAutomationRun], agentic_automation, path=["response"])

    @parametrize
    def test_raw_response_list_runs(self, client: Datagrid) -> None:
        response = client.agentic_automations.with_raw_response.list_runs()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = response.parse()
        assert_matches_type(SyncCursorIDPage[AgenticAutomationRun], agentic_automation, path=["response"])

    @parametrize
    def test_streaming_response_list_runs(self, client: Datagrid) -> None:
        with client.agentic_automations.with_streaming_response.list_runs() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = response.parse()
            assert_matches_type(SyncCursorIDPage[AgenticAutomationRun], agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve_run(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.retrieve_run(
            "id",
        )
        assert_matches_type(AgenticAutomationRun, agentic_automation, path=["response"])

    @parametrize
    def test_raw_response_retrieve_run(self, client: Datagrid) -> None:
        response = client.agentic_automations.with_raw_response.retrieve_run(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = response.parse()
        assert_matches_type(AgenticAutomationRun, agentic_automation, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_run(self, client: Datagrid) -> None:
        with client.agentic_automations.with_streaming_response.retrieve_run(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = response.parse()
            assert_matches_type(AgenticAutomationRun, agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve_run(self, client: Datagrid) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.agentic_automations.with_raw_response.retrieve_run(
                "",
            )

    @parametrize
    def test_method_update_event(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.update_event(
            id="id",
        )
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_method_update_event_with_all_params(self, client: Datagrid) -> None:
        agentic_automation = client.agentic_automations.update_event(
            id="id",
            description="description",
            enabled=True,
            name="name",
            run_conditions="run_conditions",
            trigger_event="RFIs:create",
        )
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_raw_response_update_event(self, client: Datagrid) -> None:
        response = client.agentic_automations.with_raw_response.update_event(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = response.parse()
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    def test_streaming_response_update_event(self, client: Datagrid) -> None:
        with client.agentic_automations.with_streaming_response.update_event(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = response.parse()
            assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update_event(self, client: Datagrid) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.agentic_automations.with_raw_response.update_event(
                id="",
            )


class TestAsyncAgenticAutomations:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.retrieve(
            "id",
        )
        assert_matches_type(AnyAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncDatagrid) -> None:
        response = await async_client.agentic_automations.with_raw_response.retrieve(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = await response.parse()
        assert_matches_type(AnyAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncDatagrid) -> None:
        async with async_client.agentic_automations.with_streaming_response.retrieve(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = await response.parse()
            assert_matches_type(AnyAgenticAutomation, agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncDatagrid) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.agentic_automations.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_delete(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.delete(
            "id",
        )
        assert agentic_automation is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncDatagrid) -> None:
        response = await async_client.agentic_automations.with_raw_response.delete(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = await response.parse()
        assert agentic_automation is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncDatagrid) -> None:
        async with async_client.agentic_automations.with_streaming_response.delete(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = await response.parse()
            assert agentic_automation is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncDatagrid) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.agentic_automations.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_create_event(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.create_event(
            agent_id="agent_id",
            application_id="connector.procore",
            name="name",
            trigger_event="RFIs:create",
        )
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_method_create_event_with_all_params(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.create_event(
            agent_id="agent_id",
            application_id="connector.procore",
            name="name",
            trigger_event="RFIs:create",
            description="description",
            enabled=True,
            output_channel_id="output_channel_id",
            output_channel_type="output_channel_type",
            run_conditions="run_conditions",
        )
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_raw_response_create_event(self, async_client: AsyncDatagrid) -> None:
        response = await async_client.agentic_automations.with_raw_response.create_event(
            agent_id="agent_id",
            application_id="connector.procore",
            name="name",
            trigger_event="RFIs:create",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = await response.parse()
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_streaming_response_create_event(self, async_client: AsyncDatagrid) -> None:
        async with async_client.agentic_automations.with_streaming_response.create_event(
            agent_id="agent_id",
            application_id="connector.procore",
            name="name",
            trigger_event="RFIs:create",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = await response.parse()
            assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_scheduled(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.create_scheduled(
            agent_id="agent_id",
            cron="0 9 * * 1",
            name="name",
        )
        assert_matches_type(AgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_method_create_scheduled_with_all_params(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.create_scheduled(
            agent_id="agent_id",
            cron="0 9 * * 1",
            name="name",
            description="description",
            enabled=True,
            timezone="America/New_York",
        )
        assert_matches_type(AgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_raw_response_create_scheduled(self, async_client: AsyncDatagrid) -> None:
        response = await async_client.agentic_automations.with_raw_response.create_scheduled(
            agent_id="agent_id",
            cron="0 9 * * 1",
            name="name",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = await response.parse()
        assert_matches_type(AgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_streaming_response_create_scheduled(self, async_client: AsyncDatagrid) -> None:
        async with async_client.agentic_automations.with_streaming_response.create_scheduled(
            agent_id="agent_id",
            cron="0 9 * * 1",
            name="name",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = await response.parse()
            assert_matches_type(AgenticAutomation, agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_list_runs(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.list_runs()
        assert_matches_type(AsyncCursorIDPage[AgenticAutomationRun], agentic_automation, path=["response"])

    @parametrize
    async def test_method_list_runs_with_all_params(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.list_runs(
            after="after",
            agent_id="agent_id",
            before="before",
            invocation=["automatic"],
            limit=1,
            resource_id="resource_id",
            resource_type="resource_type",
            status="queued",
            type="scheduled",
        )
        assert_matches_type(AsyncCursorIDPage[AgenticAutomationRun], agentic_automation, path=["response"])

    @parametrize
    async def test_raw_response_list_runs(self, async_client: AsyncDatagrid) -> None:
        response = await async_client.agentic_automations.with_raw_response.list_runs()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = await response.parse()
        assert_matches_type(AsyncCursorIDPage[AgenticAutomationRun], agentic_automation, path=["response"])

    @parametrize
    async def test_streaming_response_list_runs(self, async_client: AsyncDatagrid) -> None:
        async with async_client.agentic_automations.with_streaming_response.list_runs() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = await response.parse()
            assert_matches_type(AsyncCursorIDPage[AgenticAutomationRun], agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve_run(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.retrieve_run(
            "id",
        )
        assert_matches_type(AgenticAutomationRun, agentic_automation, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_run(self, async_client: AsyncDatagrid) -> None:
        response = await async_client.agentic_automations.with_raw_response.retrieve_run(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = await response.parse()
        assert_matches_type(AgenticAutomationRun, agentic_automation, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_run(self, async_client: AsyncDatagrid) -> None:
        async with async_client.agentic_automations.with_streaming_response.retrieve_run(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = await response.parse()
            assert_matches_type(AgenticAutomationRun, agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve_run(self, async_client: AsyncDatagrid) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.agentic_automations.with_raw_response.retrieve_run(
                "",
            )

    @parametrize
    async def test_method_update_event(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.update_event(
            id="id",
        )
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_method_update_event_with_all_params(self, async_client: AsyncDatagrid) -> None:
        agentic_automation = await async_client.agentic_automations.update_event(
            id="id",
            description="description",
            enabled=True,
            name="name",
            run_conditions="run_conditions",
            trigger_event="RFIs:create",
        )
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_raw_response_update_event(self, async_client: AsyncDatagrid) -> None:
        response = await async_client.agentic_automations.with_raw_response.update_event(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        agentic_automation = await response.parse()
        assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

    @parametrize
    async def test_streaming_response_update_event(self, async_client: AsyncDatagrid) -> None:
        async with async_client.agentic_automations.with_streaming_response.update_event(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            agentic_automation = await response.parse()
            assert_matches_type(AppEventAgenticAutomation, agentic_automation, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update_event(self, async_client: AsyncDatagrid) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.agentic_automations.with_raw_response.update_event(
                id="",
            )
