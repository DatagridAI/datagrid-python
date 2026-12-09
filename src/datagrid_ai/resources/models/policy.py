# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.models.llm_policy import LlmPolicy

__all__ = ["PolicyResource", "AsyncPolicyResource"]


class PolicyResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> PolicyResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#accessing-raw-response-data-eg-headers
        """
        return PolicyResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PolicyResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#with_streaming_response
        """
        return PolicyResourceWithStreamingResponse(self)

    def retrieve(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LlmPolicy:
        """
        Returns the LLM providers that the teamspace's Procore company has disabled, as
        `provider_id` values. The list is empty when the account is not linked to a
        Procore company or the company has not disabled any providers.
        """
        return self._get(
            "/models/policy",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LlmPolicy,
        )


class AsyncPolicyResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncPolicyResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPolicyResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPolicyResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#with_streaming_response
        """
        return AsyncPolicyResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LlmPolicy:
        """
        Returns the LLM providers that the teamspace's Procore company has disabled, as
        `provider_id` values. The list is empty when the account is not linked to a
        Procore company or the company has not disabled any providers.
        """
        return await self._get(
            "/models/policy",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LlmPolicy,
        )


class PolicyResourceWithRawResponse:
    def __init__(self, policy: PolicyResource) -> None:
        self._policy = policy

        self.retrieve = to_raw_response_wrapper(
            policy.retrieve,
        )


class AsyncPolicyResourceWithRawResponse:
    def __init__(self, policy: AsyncPolicyResource) -> None:
        self._policy = policy

        self.retrieve = async_to_raw_response_wrapper(
            policy.retrieve,
        )


class PolicyResourceWithStreamingResponse:
    def __init__(self, policy: PolicyResource) -> None:
        self._policy = policy

        self.retrieve = to_streamed_response_wrapper(
            policy.retrieve,
        )


class AsyncPolicyResourceWithStreamingResponse:
    def __init__(self, policy: AsyncPolicyResource) -> None:
        self._policy = policy

        self.retrieve = async_to_streamed_response_wrapper(
            policy.retrieve,
        )
