# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from datagrid_ai import Datagrid, AsyncDatagrid
from tests.utils import assert_matches_type
from datagrid_ai.types import Identity, DataSharingOptIn

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestIdentity:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_retrieve(self, client: Datagrid) -> None:
        identity = client.identity.retrieve()
        assert_matches_type(Identity, identity, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Datagrid) -> None:
        response = client.identity.with_raw_response.retrieve()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        identity = response.parse()
        assert_matches_type(Identity, identity, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Datagrid) -> None:
        with client.identity.with_streaming_response.retrieve() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            identity = response.parse()
            assert_matches_type(Identity, identity, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve_data_sharing_opt_in(self, client: Datagrid) -> None:
        identity = client.identity.retrieve_data_sharing_opt_in()
        assert_matches_type(DataSharingOptIn, identity, path=["response"])

    @parametrize
    def test_raw_response_retrieve_data_sharing_opt_in(self, client: Datagrid) -> None:
        response = client.identity.with_raw_response.retrieve_data_sharing_opt_in()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        identity = response.parse()
        assert_matches_type(DataSharingOptIn, identity, path=["response"])

    @parametrize
    def test_streaming_response_retrieve_data_sharing_opt_in(self, client: Datagrid) -> None:
        with client.identity.with_streaming_response.retrieve_data_sharing_opt_in() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            identity = response.parse()
            assert_matches_type(DataSharingOptIn, identity, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_update_data_sharing_opt_in(self, client: Datagrid) -> None:
        identity = client.identity.update_data_sharing_opt_in(
            consent=True,
        )
        assert_matches_type(DataSharingOptIn, identity, path=["response"])

    @parametrize
    def test_raw_response_update_data_sharing_opt_in(self, client: Datagrid) -> None:
        response = client.identity.with_raw_response.update_data_sharing_opt_in(
            consent=True,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        identity = response.parse()
        assert_matches_type(DataSharingOptIn, identity, path=["response"])

    @parametrize
    def test_streaming_response_update_data_sharing_opt_in(self, client: Datagrid) -> None:
        with client.identity.with_streaming_response.update_data_sharing_opt_in(
            consent=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            identity = response.parse()
            assert_matches_type(DataSharingOptIn, identity, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncIdentity:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncDatagrid) -> None:
        identity = await async_client.identity.retrieve()
        assert_matches_type(Identity, identity, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncDatagrid) -> None:
        response = await async_client.identity.with_raw_response.retrieve()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        identity = await response.parse()
        assert_matches_type(Identity, identity, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncDatagrid) -> None:
        async with async_client.identity.with_streaming_response.retrieve() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            identity = await response.parse()
            assert_matches_type(Identity, identity, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve_data_sharing_opt_in(self, async_client: AsyncDatagrid) -> None:
        identity = await async_client.identity.retrieve_data_sharing_opt_in()
        assert_matches_type(DataSharingOptIn, identity, path=["response"])

    @parametrize
    async def test_raw_response_retrieve_data_sharing_opt_in(self, async_client: AsyncDatagrid) -> None:
        response = await async_client.identity.with_raw_response.retrieve_data_sharing_opt_in()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        identity = await response.parse()
        assert_matches_type(DataSharingOptIn, identity, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve_data_sharing_opt_in(self, async_client: AsyncDatagrid) -> None:
        async with async_client.identity.with_streaming_response.retrieve_data_sharing_opt_in() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            identity = await response.parse()
            assert_matches_type(DataSharingOptIn, identity, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_update_data_sharing_opt_in(self, async_client: AsyncDatagrid) -> None:
        identity = await async_client.identity.update_data_sharing_opt_in(
            consent=True,
        )
        assert_matches_type(DataSharingOptIn, identity, path=["response"])

    @parametrize
    async def test_raw_response_update_data_sharing_opt_in(self, async_client: AsyncDatagrid) -> None:
        response = await async_client.identity.with_raw_response.update_data_sharing_opt_in(
            consent=True,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        identity = await response.parse()
        assert_matches_type(DataSharingOptIn, identity, path=["response"])

    @parametrize
    async def test_streaming_response_update_data_sharing_opt_in(self, async_client: AsyncDatagrid) -> None:
        async with async_client.identity.with_streaming_response.update_data_sharing_opt_in(
            consent=True,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            identity = await response.parse()
            assert_matches_type(DataSharingOptIn, identity, path=["response"])

        assert cast(Any, response.is_closed) is True
