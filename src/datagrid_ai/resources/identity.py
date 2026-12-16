# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..types import identity_update_data_sharing_opt_in_params
from .._types import Body, Query, Headers, NotGiven, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.identity import Identity
from ..types.data_sharing_opt_in import DataSharingOptIn

__all__ = ["IdentityResource", "AsyncIdentityResource"]


class IdentityResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> IdentityResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#accessing-raw-response-data-eg-headers
        """
        return IdentityResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> IdentityResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#with_streaming_response
        """
        return IdentityResourceWithStreamingResponse(self)

    def retrieve(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Identity:
        """
        Returns the identity of the authenticated caller — the user ID, current
        teamspace, and all teamspace memberships that the API key or JWT resolves to.
        """
        return self._get(
            "/identity",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Identity,
        )

    def retrieve_data_sharing_opt_in(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataSharingOptIn:
        """
        Returns the authenticated user's data-sharing consent together with the
        effective consent after administrator settings are applied. When
        `effective_consent` is `false` with reason `disabled_by_administrator`, feedback
        is not shared regardless of `consent`, so clients should hide the consent prompt
        and feedback controls.
        """
        return self._get(
            "/identity/data-sharing-opt-in",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataSharingOptIn,
        )

    def update_data_sharing_opt_in(
        self,
        *,
        consent: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataSharingOptIn:
        """Sets the authenticated user's data-sharing consent.

        Only a user session may
        change consent; an API key is refused. The response returns the resulting
        effective consent, which can still be `false` when an administrator has disabled
        data sharing.

        Args:
          consent: Whether the user agrees to data sharing.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._put(
            "/identity/data-sharing-opt-in",
            body=maybe_transform(
                {"consent": consent}, identity_update_data_sharing_opt_in_params.IdentityUpdateDataSharingOptInParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataSharingOptIn,
        )


class AsyncIdentityResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncIdentityResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#accessing-raw-response-data-eg-headers
        """
        return AsyncIdentityResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncIdentityResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#with_streaming_response
        """
        return AsyncIdentityResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Identity:
        """
        Returns the identity of the authenticated caller — the user ID, current
        teamspace, and all teamspace memberships that the API key or JWT resolves to.
        """
        return await self._get(
            "/identity",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Identity,
        )

    async def retrieve_data_sharing_opt_in(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataSharingOptIn:
        """
        Returns the authenticated user's data-sharing consent together with the
        effective consent after administrator settings are applied. When
        `effective_consent` is `false` with reason `disabled_by_administrator`, feedback
        is not shared regardless of `consent`, so clients should hide the consent prompt
        and feedback controls.
        """
        return await self._get(
            "/identity/data-sharing-opt-in",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataSharingOptIn,
        )

    async def update_data_sharing_opt_in(
        self,
        *,
        consent: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DataSharingOptIn:
        """Sets the authenticated user's data-sharing consent.

        Only a user session may
        change consent; an API key is refused. The response returns the resulting
        effective consent, which can still be `false` when an administrator has disabled
        data sharing.

        Args:
          consent: Whether the user agrees to data sharing.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._put(
            "/identity/data-sharing-opt-in",
            body=await async_maybe_transform(
                {"consent": consent}, identity_update_data_sharing_opt_in_params.IdentityUpdateDataSharingOptInParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DataSharingOptIn,
        )


class IdentityResourceWithRawResponse:
    def __init__(self, identity: IdentityResource) -> None:
        self._identity = identity

        self.retrieve = to_raw_response_wrapper(
            identity.retrieve,
        )
        self.retrieve_data_sharing_opt_in = to_raw_response_wrapper(
            identity.retrieve_data_sharing_opt_in,
        )
        self.update_data_sharing_opt_in = to_raw_response_wrapper(
            identity.update_data_sharing_opt_in,
        )


class AsyncIdentityResourceWithRawResponse:
    def __init__(self, identity: AsyncIdentityResource) -> None:
        self._identity = identity

        self.retrieve = async_to_raw_response_wrapper(
            identity.retrieve,
        )
        self.retrieve_data_sharing_opt_in = async_to_raw_response_wrapper(
            identity.retrieve_data_sharing_opt_in,
        )
        self.update_data_sharing_opt_in = async_to_raw_response_wrapper(
            identity.update_data_sharing_opt_in,
        )


class IdentityResourceWithStreamingResponse:
    def __init__(self, identity: IdentityResource) -> None:
        self._identity = identity

        self.retrieve = to_streamed_response_wrapper(
            identity.retrieve,
        )
        self.retrieve_data_sharing_opt_in = to_streamed_response_wrapper(
            identity.retrieve_data_sharing_opt_in,
        )
        self.update_data_sharing_opt_in = to_streamed_response_wrapper(
            identity.update_data_sharing_opt_in,
        )


class AsyncIdentityResourceWithStreamingResponse:
    def __init__(self, identity: AsyncIdentityResource) -> None:
        self._identity = identity

        self.retrieve = async_to_streamed_response_wrapper(
            identity.retrieve,
        )
        self.retrieve_data_sharing_opt_in = async_to_streamed_response_wrapper(
            identity.retrieve_data_sharing_opt_in,
        )
        self.update_data_sharing_opt_in = async_to_streamed_response_wrapper(
            identity.update_data_sharing_opt_in,
        )
