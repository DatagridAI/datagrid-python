# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from typing_extensions import Literal

import httpx

from ...types import (
    agent_list_params,
    agent_claim_params,
    agent_create_params,
    agent_update_params,
    agent_generate_params,
)
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .automations import (
    AutomationsResource,
    AsyncAutomationsResource,
    AutomationsResourceWithRawResponse,
    AsyncAutomationsResourceWithRawResponse,
    AutomationsResourceWithStreamingResponse,
    AsyncAutomationsResourceWithStreamingResponse,
)
from ...pagination import SyncCursorIDPage, AsyncCursorIDPage
from ...types.agent import Agent
from ..._base_client import AsyncPaginator, make_request_options
from .event_triggers import (
    EventTriggersResource,
    AsyncEventTriggersResource,
    EventTriggersResourceWithRawResponse,
    AsyncEventTriggersResourceWithRawResponse,
    EventTriggersResourceWithStreamingResponse,
    AsyncEventTriggersResourceWithStreamingResponse,
)
from ...types.agent_list_item import AgentListItem
from ...types.agent_claim_response import AgentClaimResponse
from ...types.agent_generate_response import AgentGenerateResponse

__all__ = ["AgentsResource", "AsyncAgentsResource"]


class AgentsResource(SyncAPIResource):
    @cached_property
    def automations(self) -> AutomationsResource:
        return AutomationsResource(self._client)

    @cached_property
    def event_triggers(self) -> EventTriggersResource:
        return EventTriggersResource(self._client)

    @cached_property
    def with_raw_response(self) -> AgentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#accessing-raw-response-data-eg-headers
        """
        return AgentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AgentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#with_streaming_response
        """
        return AgentsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        agent_model: Union[
            Literal[
                "magpie-1.1",
                "magpie-1.1-flash",
                "magpie-2.0",
                "magpie-2.5",
                "magpie-2.5-flash",
                "magpie-3.0",
                "llm-only",
            ],
            str,
            None,
        ]
        | Omit = omit,
        corpus: Optional[Iterable[agent_create_params.Corpus]] | Omit = omit,
        custom_prompt: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        disabled_tools: Optional[SequenceNotStr[agent_create_params.DisabledTool]] | Omit = omit,
        effort: Optional[Literal["Low", "Medium", "High"]] | Omit = omit,
        instructions: Optional[str] | Omit = omit,
        knowledge_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        llm_model: Union[
            Literal[
                "gemini-2.0-flash",
                "gemini-2.5-flash",
                "gemini-2.5-flash-lite",
                "gemini-2.5-pro",
                "gemini-3-flash-preview",
                "gemini-3-pro-preview",
                "gemini-3.1-flash-lite",
                "gemini-3.1-pro-preview",
                "gemini-3.5-flash",
                "gemini-3.5-flash-lite",
                "gemini-3.6-flash",
                "gemini-3.7-flash",
                "gemini-3.8-flash",
                "gemini-live-2.5-flash-native-audio",
                "gemini-1.5-flash-001",
                "gemini-1.5-flash-002",
                "gemini-2.0-flash-001",
                "gemini-2.5-flash-preview-04-17",
                "gemini-1.5-pro-001",
                "gemini-1.5-pro-002",
                "gemini-2.5-pro-preview-05-06",
                "claude-haiku-4-5@20251001",
                "claude-sonnet-4-6@default",
                "claude-opus-4-6@default",
                "claude-opus-4-7",
                "claude-opus-4-8",
                "claude-sonnet-5",
                "claude-opus-5",
                "claude-opus-5-5",
                "claude-fable-5-1",
                "claude-sonnet-5-5",
                "anthropic.claude-haiku-4-5-20251001-v1:0",
                "anthropic.claude-sonnet-4-5-20250929-v1:0",
                "anthropic.claude-sonnet-4-6",
                "anthropic.claude-opus-4-5-20251101-v1:0",
                "anthropic.claude-opus-4-6-v1",
                "anthropic.claude-opus-4-7",
                "anthropic.claude-opus-4-8",
                "anthropic.claude-sonnet-5",
                "anthropic.claude-opus-5",
                "anthropic.claude-opus-5-5",
                "anthropic.claude-fable-5-1",
                "anthropic.claude-sonnet-5-5",
                "gpt-4o-mini",
                "gpt-4o",
                "gpt-4.1-mini",
                "gpt-4.1",
                "gpt-5-mini",
                "gpt-5",
                "gpt-5.1",
                "chatgpt-4o-latest",
                "gpt-4-turbo",
                "gpt-4",
                "openai.gpt-5.5",
                "openai.gpt-5.6-luna",
                "openai.gpt-5.6-sol",
                "openai.gpt-5.6-terra",
                "openai.gpt-6-luna",
                "openai.gpt-6-sol",
                "openai.gpt-6-astra",
                "openai.gpt-6.1-sol",
                "amazon.nova-2-lite-v1:0",
            ],
            str,
            None,
        ]
        | Omit = omit,
        mcp_servers: Optional[Iterable[agent_create_params.McpServer]] | Omit = omit,
        name: Optional[str] | Omit = omit,
        planning_prompt: Optional[str] | Omit = omit,
        system_prompt: Optional[str] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tools: Optional[SequenceNotStr[agent_create_params.Tool]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Agent:
        """
        Create a new agent

        Args:
          agent_model: The agent model determines the processing mode for Converse requests. The
              Datagrid web app exposes **Ask**, **Extended**, and **Execute** as Converse
              **`chat_mode`** (`llm_router`, `light_agent`, `full_agent`). The values below
              set **`config.agent_model`** (model tier and tool limits)—use both fields when
              mirroring in-app behavior.

              When a `POST /v1/converse` request omits `config.agent_model`, an **Execute**
              turn runs the agent's own agent model. An agent that has none, including the
              default agent used when the request sends no `agent_id`, runs `magpie-3.0`. Set
              `config.agent_model` to `magpie-2.5` to keep a request on Magpie 2.5, unless
              Magpie 3.0 is enabled for the calling user in the Datagrid web app: such a
              request still runs Magpie 3.0.

              **Execute** (full tool use, planning, and multi-step reasoning; aligns with
              **Execute** in the web app / `full_agent`):

              - `magpie-2.5` — Full-agent model — faster, more adaptable, and built to handle
                a broader range of real-world tasks.

              **Retired** (still accepted; the turn runs on Magpie 3.0, and the response shape
              is unchanged):

              - `magpie-2.0`, `magpie-1.1` — Former full-agent models.
              - `magpie-1.1-flash` — Former Extended model. Requests that specify any tool
                other than `semantic_search` are still rejected with a 400 error.

              Agents saved with a retired agent model also run on Magpie 3.0. Magpie 3.0 does
              not use `planning_prompt`.

              **Direct LLM** (no tool execution; **`agent_model` only**—**Ask** in the web app
              is `chat_mode: llm_router`, not `magpie-1.1-flash`):

              - `llm-only` — Runs a direct LLM conversation with no planning or tool calls. A
                400 error will be returned if tools are specified.

              **Magpie 3.0**:

              - `magpie-3.0` — Available on the public Converse API. In-app rollout flags do
                not apply to this request. Configure it with `instructions` and `effort`. When
                set, `instructions` replaces `system_prompt` and `custom_prompt`; it does not
                use `planning_prompt`. An agent created without `agent_model` copies its
                `system_prompt` and `custom_prompt` into `instructions`, so later changes to
                those prompts have no effect.

              Can also accept any custom string value for future model versions.

          corpus: Array of corpus items the agent should use during the converse. When omitted,
              all knowledge is used.

          custom_prompt: Magpie 2.5 field. Use custom prompt to instruct the style and formatting of the
              agent's response. On Magpie 3.0, use `instructions`, which replace this prompt
              when set. Sent in converse `config`, it runs alongside the saved `instructions`
              for that turn.

          description: The description of the agent

          disabled_tools: Array of the agent tools to disable. Disabling is performed after the
              'agent_tools' rules are applied. For example, agent_tools: null and
              disabled_tools: [data_analysis] will enable everything but the data_analysis
              tool. If nothing or [] is provided, nothing is disabled and therefore only the
              agent_tools setting is relevant.

          effort: Magpie 3.0 effort: how much model capability the agent spends on each turn.
              `Low` is the fastest and cheapest, `High` the most capable. Datagrid picks the
              model for the effort from the models available to the teamspace. Magpie 2.5
              ignores it.

              `config.llm_model` on a `POST /v1/converse` request overrides effort: that turn
              runs the requested model. An agent's saved `llm_model` runs only while the agent
              has no effort. A Magpie 3.0 agent created without `agent_model` starts at
              `Medium`. On create and update, omit the field to keep the current value, or
              send `null` to clear it; a value with no available model for the teamspace is
              rejected with a 400 error. On `POST /v1/converse`, `config.effort` applies to
              that turn only, and only when the agent is saved on Magpie 3.0.

          instructions: Magpie 3.0 instructions: everything the agent should know about its role, how to
              work, and how to format its answers, in one field. On Magpie 3.0 they replace
              `system_prompt`, `custom_prompt` and `planning_prompt`. Magpie 2.5 ignores them.

              The limit is 65,535 bytes of UTF-8. On create and update, omit the field to keep
              the current value, or send `null` to clear it. On `POST /v1/converse`,
              `config.instructions` applies to that turn only.

          knowledge_ids: Deprecated, use corpus instead. Array of Knowledge IDs the agent should use
              during the converse. When omitted, all knowledge is used.

          llm_model: The LLM used to generate responses. Any id returned by `GET /v1/models` with
              `type: llm` is accepted; the enum lists the ids known when this spec was
              generated. Deprecated Gemini 2.x Flash ids are accepted for backward
              compatibility and automatically run as gemini-3.1-flash-lite.

          mcp_servers: Registered MCP servers to enable for this agent.

          name: The name of the agent

          planning_prompt: Magpie 2.5 only. Define the planning strategy your AI Agent should use when
              breaking down tasks and solving problems. Magpie 3.0 does not use it; put
              planning guidance in `instructions`.

          system_prompt: Magpie 2.5 field. Directs your AI Agent's operational behavior. On Magpie 3.0,
              use `instructions`, which replace this prompt when set. Sent in converse
              `config`, it replaces the saved `instructions` for that turn.

          temperature: Sampling temperature for model output. Lower values are more deterministic;
              higher values are more diverse.

          tools: Array of the agent tools to enable. If not provided, or null is provided -
              default tools of the agent are used. If empty list provided - none of the tools
              are used. When connection_id is set for a tool, it will use that specific
              connection instead of the default one.

              **Structured outputs (Converse):** All `agent_model` values support JSON Schema
              constrained responses via **`text.format`** on the Converse request. Responses
              are validated server-side against the schema and returned as a `json` content
              item; output that cannot be made schema-valid is rejected with a deterministic
              `structured_output_generation_failed` error instead of being returned as a
              success.

              **Tool availability by agent model** (aligned with in-app **Execute** /
              **Extended** / direct LLM; see Converse `chat_mode` for **Ask** vs
              `agent_model`):

              - **Execute** (`magpie-2.5`, `magpie-3.0`, and the retired `magpie-2.0` and
                `magpie-1.1`, which run on Magpie 3.0): All tools below are available.
              - **Retired** `magpie-1.1-flash`: the turn runs on Magpie 3.0, but requests that
                specify any tool other than `semantic_search` are still rejected with a 400
                error.
              - **Direct LLM** (`llm-only`): No tools are executed. Requests specifying tools
                will be rejected with a 400 error.

              Knowledge management tools:

              - data_analysis: Answer statistical or analytical questions like "Show my
                quarterly revenue growth"
              - semantic_search: Search knowledge through natural language queries.
              - agent_memory: Agents can remember experiences, conversations and user
                preferences.
              - schema_info: Helps the Agent understand column names and dataset purpose.
                Avoid disabling
              - table_info: Allow the AI Agent to get information about datasets and schemas
              - create_dataset: Agents respond with data tables
              - charts: Agents render charts inline in the conversation (bar, line, area,
                combo, pie, funnel, gauge, treemap, scorecard).

              Actions:

              - calendar: Allow the Agent to access and make changes to your Google Calendar
              - schedule_recurring_message_tool: Eliminate busywork such as: "Send a summary
                of today's meetings at 5pm on workdays"

              Data processing tools:

              - data_classification: Agents handle queries like "Label these emails as high,
                medium, or low priority"
              - data_extraction: Helps the agent understand data from other tools. Avoid
                disabling
              - image_detection: Extract information from images using AI
              - pdf_extraction: Extraction of information from PDFs using AI

              Enhanced response tools:

              - connect_data: Agents provide buttons to import data in response to queries
                like "Connect Hubspot"
              - download_data: Agents handle queries like "download the table as CSV"

              Web tools:

              - web_search: Agents search the internet, and provide links to their sources
              - fetch_url: Fetch URL content
              - company_prospect_researcher: Agents provide information about companies
              - people_prospect_researcher: Agents provide information about people

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/agents",
            body=maybe_transform(
                {
                    "agent_model": agent_model,
                    "corpus": corpus,
                    "custom_prompt": custom_prompt,
                    "description": description,
                    "disabled_tools": disabled_tools,
                    "effort": effort,
                    "instructions": instructions,
                    "knowledge_ids": knowledge_ids,
                    "llm_model": llm_model,
                    "mcp_servers": mcp_servers,
                    "name": name,
                    "planning_prompt": planning_prompt,
                    "system_prompt": system_prompt,
                    "temperature": temperature,
                    "tools": tools,
                },
                agent_create_params.AgentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Agent,
        )

    def retrieve(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Agent:
        """Get one agent, including its `corpus` and `knowledge_ids`.

        List still returns
        those fields, marked deprecated.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._get(
            path_template("/agents/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Agent,
        )

    def update(
        self,
        agent_id: str,
        *,
        agent_model: Union[
            Literal[
                "magpie-1.1",
                "magpie-1.1-flash",
                "magpie-2.0",
                "magpie-2.5",
                "magpie-2.5-flash",
                "magpie-3.0",
                "llm-only",
            ],
            str,
            None,
        ]
        | Omit = omit,
        corpus: Optional[Iterable[agent_update_params.Corpus]] | Omit = omit,
        custom_prompt: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        disabled_tools: Optional[SequenceNotStr[agent_update_params.DisabledTool]] | Omit = omit,
        effort: Optional[Literal["Low", "Medium", "High"]] | Omit = omit,
        emoji: Optional[str] | Omit = omit,
        instructions: Optional[str] | Omit = omit,
        knowledge_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        llm_model: Union[
            Literal[
                "gemini-2.0-flash",
                "gemini-2.5-flash",
                "gemini-2.5-flash-lite",
                "gemini-2.5-pro",
                "gemini-3-flash-preview",
                "gemini-3-pro-preview",
                "gemini-3.1-flash-lite",
                "gemini-3.1-pro-preview",
                "gemini-3.5-flash",
                "gemini-3.5-flash-lite",
                "gemini-3.6-flash",
                "gemini-3.7-flash",
                "gemini-3.8-flash",
                "gemini-live-2.5-flash-native-audio",
                "gemini-1.5-flash-001",
                "gemini-1.5-flash-002",
                "gemini-2.0-flash-001",
                "gemini-2.5-flash-preview-04-17",
                "gemini-1.5-pro-001",
                "gemini-1.5-pro-002",
                "gemini-2.5-pro-preview-05-06",
                "claude-haiku-4-5@20251001",
                "claude-sonnet-4-6@default",
                "claude-opus-4-6@default",
                "claude-opus-4-7",
                "claude-opus-4-8",
                "claude-sonnet-5",
                "claude-opus-5",
                "claude-opus-5-5",
                "claude-fable-5-1",
                "claude-sonnet-5-5",
                "anthropic.claude-haiku-4-5-20251001-v1:0",
                "anthropic.claude-sonnet-4-5-20250929-v1:0",
                "anthropic.claude-sonnet-4-6",
                "anthropic.claude-opus-4-5-20251101-v1:0",
                "anthropic.claude-opus-4-6-v1",
                "anthropic.claude-opus-4-7",
                "anthropic.claude-opus-4-8",
                "anthropic.claude-sonnet-5",
                "anthropic.claude-opus-5",
                "anthropic.claude-opus-5-5",
                "anthropic.claude-fable-5-1",
                "anthropic.claude-sonnet-5-5",
                "gpt-4o-mini",
                "gpt-4o",
                "gpt-4.1-mini",
                "gpt-4.1",
                "gpt-5-mini",
                "gpt-5",
                "gpt-5.1",
                "chatgpt-4o-latest",
                "gpt-4-turbo",
                "gpt-4",
                "openai.gpt-5.5",
                "openai.gpt-5.6-luna",
                "openai.gpt-5.6-sol",
                "openai.gpt-5.6-terra",
                "openai.gpt-6-luna",
                "openai.gpt-6-sol",
                "openai.gpt-6-astra",
                "openai.gpt-6.1-sol",
                "amazon.nova-2-lite-v1:0",
            ],
            str,
            None,
        ]
        | Omit = omit,
        mcp_servers: Optional[Iterable[agent_update_params.McpServer]] | Omit = omit,
        name: Optional[str] | Omit = omit,
        planning_prompt: Optional[str] | Omit = omit,
        system_prompt: Optional[str] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tools: Optional[SequenceNotStr[agent_update_params.Tool]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Agent:
        """
        Update an agent configuration

        Args:
          agent_model: The agent model determines the processing mode for Converse requests. The
              Datagrid web app exposes **Ask**, **Extended**, and **Execute** as Converse
              **`chat_mode`** (`llm_router`, `light_agent`, `full_agent`). The values below
              set **`config.agent_model`** (model tier and tool limits)—use both fields when
              mirroring in-app behavior.

              When a `POST /v1/converse` request omits `config.agent_model`, an **Execute**
              turn runs the agent's own agent model. An agent that has none, including the
              default agent used when the request sends no `agent_id`, runs `magpie-3.0`. Set
              `config.agent_model` to `magpie-2.5` to keep a request on Magpie 2.5, unless
              Magpie 3.0 is enabled for the calling user in the Datagrid web app: such a
              request still runs Magpie 3.0.

              **Execute** (full tool use, planning, and multi-step reasoning; aligns with
              **Execute** in the web app / `full_agent`):

              - `magpie-2.5` — Full-agent model — faster, more adaptable, and built to handle
                a broader range of real-world tasks.

              **Retired** (still accepted; the turn runs on Magpie 3.0, and the response shape
              is unchanged):

              - `magpie-2.0`, `magpie-1.1` — Former full-agent models.
              - `magpie-1.1-flash` — Former Extended model. Requests that specify any tool
                other than `semantic_search` are still rejected with a 400 error.

              Agents saved with a retired agent model also run on Magpie 3.0. Magpie 3.0 does
              not use `planning_prompt`.

              **Direct LLM** (no tool execution; **`agent_model` only**—**Ask** in the web app
              is `chat_mode: llm_router`, not `magpie-1.1-flash`):

              - `llm-only` — Runs a direct LLM conversation with no planning or tool calls. A
                400 error will be returned if tools are specified.

              **Magpie 3.0**:

              - `magpie-3.0` — Available on the public Converse API. In-app rollout flags do
                not apply to this request. Configure it with `instructions` and `effort`. When
                set, `instructions` replaces `system_prompt` and `custom_prompt`; it does not
                use `planning_prompt`. An agent created without `agent_model` copies its
                `system_prompt` and `custom_prompt` into `instructions`, so later changes to
                those prompts have no effect.

              Can also accept any custom string value for future model versions.

          corpus: Array of corpus items the agent should use during the converse. When omitted,
              all knowledge is used.

          custom_prompt: Magpie 2.5 field. Use custom prompt to instruct the style and formatting of the
              agent's response. On Magpie 3.0, use `instructions`, which replace this prompt
              when set. Sent in converse `config`, it runs alongside the saved `instructions`
              for that turn.

          description: The description of the agent

          disabled_tools: Array of the agent tools to disable. Disabling is performed after the
              'agent_tools' rules are applied. For example, agent_tools: null and
              disabled_tools: [data_analysis] will enable everything but the data_analysis
              tool. If nothing or [] is provided, nothing is disabled and therefore only the
              agent_tools setting is relevant.

          effort: Magpie 3.0 effort: how much model capability the agent spends on each turn.
              `Low` is the fastest and cheapest, `High` the most capable. Datagrid picks the
              model for the effort from the models available to the teamspace. Magpie 2.5
              ignores it.

              `config.llm_model` on a `POST /v1/converse` request overrides effort: that turn
              runs the requested model. An agent's saved `llm_model` runs only while the agent
              has no effort. A Magpie 3.0 agent created without `agent_model` starts at
              `Medium`. On create and update, omit the field to keep the current value, or
              send `null` to clear it; a value with no available model for the teamspace is
              rejected with a 400 error. On `POST /v1/converse`, `config.effort` applies to
              that turn only, and only when the agent is saved on Magpie 3.0.

          emoji: The emoji of the agent

          instructions: Magpie 3.0 instructions: everything the agent should know about its role, how to
              work, and how to format its answers, in one field. On Magpie 3.0 they replace
              `system_prompt`, `custom_prompt` and `planning_prompt`. Magpie 2.5 ignores them.

              The limit is 65,535 bytes of UTF-8. On create and update, omit the field to keep
              the current value, or send `null` to clear it. On `POST /v1/converse`,
              `config.instructions` applies to that turn only.

          knowledge_ids: Deprecated, use corpus instead. Array of Knowledge IDs the agent should use
              during the converse. When omitted, all knowledge is used.

          llm_model: The LLM used to generate responses. Any id returned by `GET /v1/models` with
              `type: llm` is accepted; the enum lists the ids known when this spec was
              generated. Deprecated Gemini 2.x Flash ids are accepted for backward
              compatibility and automatically run as gemini-3.1-flash-lite.

          mcp_servers: Registered MCP servers to enable for this agent.

          name: The name of the agent

          planning_prompt: Magpie 2.5 only. Define the planning strategy your AI Agent should use when
              breaking down tasks and solving problems. Magpie 3.0 does not use it; put
              planning guidance in `instructions`.

          system_prompt: Magpie 2.5 field. Directs your AI Agent's operational behavior. On Magpie 3.0,
              use `instructions`, which replace this prompt when set. Sent in converse
              `config`, it replaces the saved `instructions` for that turn.

          temperature: Sampling temperature for model output. Lower values are more deterministic;
              higher values are more diverse.

          tools: Array of the agent tools to enable. If not provided, or null is provided -
              default tools of the agent are used. If empty list provided - none of the tools
              are used. When connection_id is set for a tool, it will use that specific
              connection instead of the default one.

              **Structured outputs (Converse):** All `agent_model` values support JSON Schema
              constrained responses via **`text.format`** on the Converse request. Responses
              are validated server-side against the schema and returned as a `json` content
              item; output that cannot be made schema-valid is rejected with a deterministic
              `structured_output_generation_failed` error instead of being returned as a
              success.

              **Tool availability by agent model** (aligned with in-app **Execute** /
              **Extended** / direct LLM; see Converse `chat_mode` for **Ask** vs
              `agent_model`):

              - **Execute** (`magpie-2.5`, `magpie-3.0`, and the retired `magpie-2.0` and
                `magpie-1.1`, which run on Magpie 3.0): All tools below are available.
              - **Retired** `magpie-1.1-flash`: the turn runs on Magpie 3.0, but requests that
                specify any tool other than `semantic_search` are still rejected with a 400
                error.
              - **Direct LLM** (`llm-only`): No tools are executed. Requests specifying tools
                will be rejected with a 400 error.

              Knowledge management tools:

              - data_analysis: Answer statistical or analytical questions like "Show my
                quarterly revenue growth"
              - semantic_search: Search knowledge through natural language queries.
              - agent_memory: Agents can remember experiences, conversations and user
                preferences.
              - schema_info: Helps the Agent understand column names and dataset purpose.
                Avoid disabling
              - table_info: Allow the AI Agent to get information about datasets and schemas
              - create_dataset: Agents respond with data tables
              - charts: Agents render charts inline in the conversation (bar, line, area,
                combo, pie, funnel, gauge, treemap, scorecard).

              Actions:

              - calendar: Allow the Agent to access and make changes to your Google Calendar
              - schedule_recurring_message_tool: Eliminate busywork such as: "Send a summary
                of today's meetings at 5pm on workdays"

              Data processing tools:

              - data_classification: Agents handle queries like "Label these emails as high,
                medium, or low priority"
              - data_extraction: Helps the agent understand data from other tools. Avoid
                disabling
              - image_detection: Extract information from images using AI
              - pdf_extraction: Extraction of information from PDFs using AI

              Enhanced response tools:

              - connect_data: Agents provide buttons to import data in response to queries
                like "Connect Hubspot"
              - download_data: Agents handle queries like "download the table as CSV"

              Web tools:

              - web_search: Agents search the internet, and provide links to their sources
              - fetch_url: Fetch URL content
              - company_prospect_researcher: Agents provide information about companies
              - people_prospect_researcher: Agents provide information about people

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return self._patch(
            path_template("/agents/{agent_id}", agent_id=agent_id),
            body=maybe_transform(
                {
                    "agent_model": agent_model,
                    "corpus": corpus,
                    "custom_prompt": custom_prompt,
                    "description": description,
                    "disabled_tools": disabled_tools,
                    "effort": effort,
                    "emoji": emoji,
                    "instructions": instructions,
                    "knowledge_ids": knowledge_ids,
                    "llm_model": llm_model,
                    "mcp_servers": mcp_servers,
                    "name": name,
                    "planning_prompt": planning_prompt,
                    "system_prompt": system_prompt,
                    "temperature": temperature,
                    "tools": tools,
                },
                agent_update_params.AgentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Agent,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        limit: int | Omit = omit,
        search: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorIDPage[AgentListItem]:
        """List agents for the authenticated organization.

        `corpus` and `knowledge_ids` are
        deprecated on this endpoint and still returned from the agent's stored
        selectors. Null means all knowledge. They do not expand tenant datasets and
        tables. Retrieve an agent to read knowledge scope after they are removed from
        list.

        Args:
          after: A cursor to use in pagination. `after` is an object ID that defines your place
              in the list. For example, if you make a list request and receive 100 objects,
              ending with `obj_foo`, your subsequent call can include `after=obj_foo` to fetch
              the next page of the list.

          before: A cursor to use in pagination. `before` is an object ID that defines your place
              in the list. For example, if you make a list request and receive 100 objects,
              starting with `obj_bar`, your subsequent call can include `before=obj_bar` to
              fetch the previous page of the list.

          limit: The limit on the number of objects to return, ranging between 1 and 100.

          search: Optional search string to filter agents by name. Case-insensitive partial match.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/agents",
            page=SyncCursorIDPage[AgentListItem],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "limit": limit,
                        "search": search,
                    },
                    agent_list_params.AgentListParams,
                ),
            ),
            model=AgentListItem,
        )

    def delete(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete an agent

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/agents/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def claim(
        self,
        *,
        claim_token: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentClaimResponse:
        """
        Redeem a `claim_token` from a prior `POST /agents/generate` call to retrieve the
        generated agent template. The token is consumed (single-use). Use the returned
        template to pre-populate the agent creation dialog.

        Args:
          claim_token: The claim token returned from `POST /agents/generate`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/agents/claim",
            body=maybe_transform({"claim_token": claim_token}, agent_claim_params.AgentClaimParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentClaimResponse,
        )

    def generate(
        self,
        *,
        prompt: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentGenerateResponse:
        """Generate an AI agent configuration from a natural language description.

        Uses the
        same LLM-powered generation as the in-product agent builder. This is a public
        endpoint that does not require authentication. Rate limited to 5 requests per
        day per IP address. The response includes a `claim_token` that can be redeemed
        via `POST /agents/claim` after signing up to persist the agent.

        Args:
          prompt: Natural language description of the agent you want. e.g. "I want an agent that
              helps my sales team answer product questions and draft follow-up emails."

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/agents/generate",
            body=maybe_transform({"prompt": prompt}, agent_generate_params.AgentGenerateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentGenerateResponse,
        )


class AsyncAgentsResource(AsyncAPIResource):
    @cached_property
    def automations(self) -> AsyncAutomationsResource:
        return AsyncAutomationsResource(self._client)

    @cached_property
    def event_triggers(self) -> AsyncEventTriggersResource:
        return AsyncEventTriggersResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncAgentsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAgentsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAgentsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/DatagridAI/datagrid-python#with_streaming_response
        """
        return AsyncAgentsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        agent_model: Union[
            Literal[
                "magpie-1.1",
                "magpie-1.1-flash",
                "magpie-2.0",
                "magpie-2.5",
                "magpie-2.5-flash",
                "magpie-3.0",
                "llm-only",
            ],
            str,
            None,
        ]
        | Omit = omit,
        corpus: Optional[Iterable[agent_create_params.Corpus]] | Omit = omit,
        custom_prompt: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        disabled_tools: Optional[SequenceNotStr[agent_create_params.DisabledTool]] | Omit = omit,
        effort: Optional[Literal["Low", "Medium", "High"]] | Omit = omit,
        instructions: Optional[str] | Omit = omit,
        knowledge_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        llm_model: Union[
            Literal[
                "gemini-2.0-flash",
                "gemini-2.5-flash",
                "gemini-2.5-flash-lite",
                "gemini-2.5-pro",
                "gemini-3-flash-preview",
                "gemini-3-pro-preview",
                "gemini-3.1-flash-lite",
                "gemini-3.1-pro-preview",
                "gemini-3.5-flash",
                "gemini-3.5-flash-lite",
                "gemini-3.6-flash",
                "gemini-3.7-flash",
                "gemini-3.8-flash",
                "gemini-live-2.5-flash-native-audio",
                "gemini-1.5-flash-001",
                "gemini-1.5-flash-002",
                "gemini-2.0-flash-001",
                "gemini-2.5-flash-preview-04-17",
                "gemini-1.5-pro-001",
                "gemini-1.5-pro-002",
                "gemini-2.5-pro-preview-05-06",
                "claude-haiku-4-5@20251001",
                "claude-sonnet-4-6@default",
                "claude-opus-4-6@default",
                "claude-opus-4-7",
                "claude-opus-4-8",
                "claude-sonnet-5",
                "claude-opus-5",
                "claude-opus-5-5",
                "claude-fable-5-1",
                "claude-sonnet-5-5",
                "anthropic.claude-haiku-4-5-20251001-v1:0",
                "anthropic.claude-sonnet-4-5-20250929-v1:0",
                "anthropic.claude-sonnet-4-6",
                "anthropic.claude-opus-4-5-20251101-v1:0",
                "anthropic.claude-opus-4-6-v1",
                "anthropic.claude-opus-4-7",
                "anthropic.claude-opus-4-8",
                "anthropic.claude-sonnet-5",
                "anthropic.claude-opus-5",
                "anthropic.claude-opus-5-5",
                "anthropic.claude-fable-5-1",
                "anthropic.claude-sonnet-5-5",
                "gpt-4o-mini",
                "gpt-4o",
                "gpt-4.1-mini",
                "gpt-4.1",
                "gpt-5-mini",
                "gpt-5",
                "gpt-5.1",
                "chatgpt-4o-latest",
                "gpt-4-turbo",
                "gpt-4",
                "openai.gpt-5.5",
                "openai.gpt-5.6-luna",
                "openai.gpt-5.6-sol",
                "openai.gpt-5.6-terra",
                "openai.gpt-6-luna",
                "openai.gpt-6-sol",
                "openai.gpt-6-astra",
                "openai.gpt-6.1-sol",
                "amazon.nova-2-lite-v1:0",
            ],
            str,
            None,
        ]
        | Omit = omit,
        mcp_servers: Optional[Iterable[agent_create_params.McpServer]] | Omit = omit,
        name: Optional[str] | Omit = omit,
        planning_prompt: Optional[str] | Omit = omit,
        system_prompt: Optional[str] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tools: Optional[SequenceNotStr[agent_create_params.Tool]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Agent:
        """
        Create a new agent

        Args:
          agent_model: The agent model determines the processing mode for Converse requests. The
              Datagrid web app exposes **Ask**, **Extended**, and **Execute** as Converse
              **`chat_mode`** (`llm_router`, `light_agent`, `full_agent`). The values below
              set **`config.agent_model`** (model tier and tool limits)—use both fields when
              mirroring in-app behavior.

              When a `POST /v1/converse` request omits `config.agent_model`, an **Execute**
              turn runs the agent's own agent model. An agent that has none, including the
              default agent used when the request sends no `agent_id`, runs `magpie-3.0`. Set
              `config.agent_model` to `magpie-2.5` to keep a request on Magpie 2.5, unless
              Magpie 3.0 is enabled for the calling user in the Datagrid web app: such a
              request still runs Magpie 3.0.

              **Execute** (full tool use, planning, and multi-step reasoning; aligns with
              **Execute** in the web app / `full_agent`):

              - `magpie-2.5` — Full-agent model — faster, more adaptable, and built to handle
                a broader range of real-world tasks.

              **Retired** (still accepted; the turn runs on Magpie 3.0, and the response shape
              is unchanged):

              - `magpie-2.0`, `magpie-1.1` — Former full-agent models.
              - `magpie-1.1-flash` — Former Extended model. Requests that specify any tool
                other than `semantic_search` are still rejected with a 400 error.

              Agents saved with a retired agent model also run on Magpie 3.0. Magpie 3.0 does
              not use `planning_prompt`.

              **Direct LLM** (no tool execution; **`agent_model` only**—**Ask** in the web app
              is `chat_mode: llm_router`, not `magpie-1.1-flash`):

              - `llm-only` — Runs a direct LLM conversation with no planning or tool calls. A
                400 error will be returned if tools are specified.

              **Magpie 3.0**:

              - `magpie-3.0` — Available on the public Converse API. In-app rollout flags do
                not apply to this request. Configure it with `instructions` and `effort`. When
                set, `instructions` replaces `system_prompt` and `custom_prompt`; it does not
                use `planning_prompt`. An agent created without `agent_model` copies its
                `system_prompt` and `custom_prompt` into `instructions`, so later changes to
                those prompts have no effect.

              Can also accept any custom string value for future model versions.

          corpus: Array of corpus items the agent should use during the converse. When omitted,
              all knowledge is used.

          custom_prompt: Magpie 2.5 field. Use custom prompt to instruct the style and formatting of the
              agent's response. On Magpie 3.0, use `instructions`, which replace this prompt
              when set. Sent in converse `config`, it runs alongside the saved `instructions`
              for that turn.

          description: The description of the agent

          disabled_tools: Array of the agent tools to disable. Disabling is performed after the
              'agent_tools' rules are applied. For example, agent_tools: null and
              disabled_tools: [data_analysis] will enable everything but the data_analysis
              tool. If nothing or [] is provided, nothing is disabled and therefore only the
              agent_tools setting is relevant.

          effort: Magpie 3.0 effort: how much model capability the agent spends on each turn.
              `Low` is the fastest and cheapest, `High` the most capable. Datagrid picks the
              model for the effort from the models available to the teamspace. Magpie 2.5
              ignores it.

              `config.llm_model` on a `POST /v1/converse` request overrides effort: that turn
              runs the requested model. An agent's saved `llm_model` runs only while the agent
              has no effort. A Magpie 3.0 agent created without `agent_model` starts at
              `Medium`. On create and update, omit the field to keep the current value, or
              send `null` to clear it; a value with no available model for the teamspace is
              rejected with a 400 error. On `POST /v1/converse`, `config.effort` applies to
              that turn only, and only when the agent is saved on Magpie 3.0.

          instructions: Magpie 3.0 instructions: everything the agent should know about its role, how to
              work, and how to format its answers, in one field. On Magpie 3.0 they replace
              `system_prompt`, `custom_prompt` and `planning_prompt`. Magpie 2.5 ignores them.

              The limit is 65,535 bytes of UTF-8. On create and update, omit the field to keep
              the current value, or send `null` to clear it. On `POST /v1/converse`,
              `config.instructions` applies to that turn only.

          knowledge_ids: Deprecated, use corpus instead. Array of Knowledge IDs the agent should use
              during the converse. When omitted, all knowledge is used.

          llm_model: The LLM used to generate responses. Any id returned by `GET /v1/models` with
              `type: llm` is accepted; the enum lists the ids known when this spec was
              generated. Deprecated Gemini 2.x Flash ids are accepted for backward
              compatibility and automatically run as gemini-3.1-flash-lite.

          mcp_servers: Registered MCP servers to enable for this agent.

          name: The name of the agent

          planning_prompt: Magpie 2.5 only. Define the planning strategy your AI Agent should use when
              breaking down tasks and solving problems. Magpie 3.0 does not use it; put
              planning guidance in `instructions`.

          system_prompt: Magpie 2.5 field. Directs your AI Agent's operational behavior. On Magpie 3.0,
              use `instructions`, which replace this prompt when set. Sent in converse
              `config`, it replaces the saved `instructions` for that turn.

          temperature: Sampling temperature for model output. Lower values are more deterministic;
              higher values are more diverse.

          tools: Array of the agent tools to enable. If not provided, or null is provided -
              default tools of the agent are used. If empty list provided - none of the tools
              are used. When connection_id is set for a tool, it will use that specific
              connection instead of the default one.

              **Structured outputs (Converse):** All `agent_model` values support JSON Schema
              constrained responses via **`text.format`** on the Converse request. Responses
              are validated server-side against the schema and returned as a `json` content
              item; output that cannot be made schema-valid is rejected with a deterministic
              `structured_output_generation_failed` error instead of being returned as a
              success.

              **Tool availability by agent model** (aligned with in-app **Execute** /
              **Extended** / direct LLM; see Converse `chat_mode` for **Ask** vs
              `agent_model`):

              - **Execute** (`magpie-2.5`, `magpie-3.0`, and the retired `magpie-2.0` and
                `magpie-1.1`, which run on Magpie 3.0): All tools below are available.
              - **Retired** `magpie-1.1-flash`: the turn runs on Magpie 3.0, but requests that
                specify any tool other than `semantic_search` are still rejected with a 400
                error.
              - **Direct LLM** (`llm-only`): No tools are executed. Requests specifying tools
                will be rejected with a 400 error.

              Knowledge management tools:

              - data_analysis: Answer statistical or analytical questions like "Show my
                quarterly revenue growth"
              - semantic_search: Search knowledge through natural language queries.
              - agent_memory: Agents can remember experiences, conversations and user
                preferences.
              - schema_info: Helps the Agent understand column names and dataset purpose.
                Avoid disabling
              - table_info: Allow the AI Agent to get information about datasets and schemas
              - create_dataset: Agents respond with data tables
              - charts: Agents render charts inline in the conversation (bar, line, area,
                combo, pie, funnel, gauge, treemap, scorecard).

              Actions:

              - calendar: Allow the Agent to access and make changes to your Google Calendar
              - schedule_recurring_message_tool: Eliminate busywork such as: "Send a summary
                of today's meetings at 5pm on workdays"

              Data processing tools:

              - data_classification: Agents handle queries like "Label these emails as high,
                medium, or low priority"
              - data_extraction: Helps the agent understand data from other tools. Avoid
                disabling
              - image_detection: Extract information from images using AI
              - pdf_extraction: Extraction of information from PDFs using AI

              Enhanced response tools:

              - connect_data: Agents provide buttons to import data in response to queries
                like "Connect Hubspot"
              - download_data: Agents handle queries like "download the table as CSV"

              Web tools:

              - web_search: Agents search the internet, and provide links to their sources
              - fetch_url: Fetch URL content
              - company_prospect_researcher: Agents provide information about companies
              - people_prospect_researcher: Agents provide information about people

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/agents",
            body=await async_maybe_transform(
                {
                    "agent_model": agent_model,
                    "corpus": corpus,
                    "custom_prompt": custom_prompt,
                    "description": description,
                    "disabled_tools": disabled_tools,
                    "effort": effort,
                    "instructions": instructions,
                    "knowledge_ids": knowledge_ids,
                    "llm_model": llm_model,
                    "mcp_servers": mcp_servers,
                    "name": name,
                    "planning_prompt": planning_prompt,
                    "system_prompt": system_prompt,
                    "temperature": temperature,
                    "tools": tools,
                },
                agent_create_params.AgentCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Agent,
        )

    async def retrieve(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Agent:
        """Get one agent, including its `corpus` and `knowledge_ids`.

        List still returns
        those fields, marked deprecated.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._get(
            path_template("/agents/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Agent,
        )

    async def update(
        self,
        agent_id: str,
        *,
        agent_model: Union[
            Literal[
                "magpie-1.1",
                "magpie-1.1-flash",
                "magpie-2.0",
                "magpie-2.5",
                "magpie-2.5-flash",
                "magpie-3.0",
                "llm-only",
            ],
            str,
            None,
        ]
        | Omit = omit,
        corpus: Optional[Iterable[agent_update_params.Corpus]] | Omit = omit,
        custom_prompt: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        disabled_tools: Optional[SequenceNotStr[agent_update_params.DisabledTool]] | Omit = omit,
        effort: Optional[Literal["Low", "Medium", "High"]] | Omit = omit,
        emoji: Optional[str] | Omit = omit,
        instructions: Optional[str] | Omit = omit,
        knowledge_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        llm_model: Union[
            Literal[
                "gemini-2.0-flash",
                "gemini-2.5-flash",
                "gemini-2.5-flash-lite",
                "gemini-2.5-pro",
                "gemini-3-flash-preview",
                "gemini-3-pro-preview",
                "gemini-3.1-flash-lite",
                "gemini-3.1-pro-preview",
                "gemini-3.5-flash",
                "gemini-3.5-flash-lite",
                "gemini-3.6-flash",
                "gemini-3.7-flash",
                "gemini-3.8-flash",
                "gemini-live-2.5-flash-native-audio",
                "gemini-1.5-flash-001",
                "gemini-1.5-flash-002",
                "gemini-2.0-flash-001",
                "gemini-2.5-flash-preview-04-17",
                "gemini-1.5-pro-001",
                "gemini-1.5-pro-002",
                "gemini-2.5-pro-preview-05-06",
                "claude-haiku-4-5@20251001",
                "claude-sonnet-4-6@default",
                "claude-opus-4-6@default",
                "claude-opus-4-7",
                "claude-opus-4-8",
                "claude-sonnet-5",
                "claude-opus-5",
                "claude-opus-5-5",
                "claude-fable-5-1",
                "claude-sonnet-5-5",
                "anthropic.claude-haiku-4-5-20251001-v1:0",
                "anthropic.claude-sonnet-4-5-20250929-v1:0",
                "anthropic.claude-sonnet-4-6",
                "anthropic.claude-opus-4-5-20251101-v1:0",
                "anthropic.claude-opus-4-6-v1",
                "anthropic.claude-opus-4-7",
                "anthropic.claude-opus-4-8",
                "anthropic.claude-sonnet-5",
                "anthropic.claude-opus-5",
                "anthropic.claude-opus-5-5",
                "anthropic.claude-fable-5-1",
                "anthropic.claude-sonnet-5-5",
                "gpt-4o-mini",
                "gpt-4o",
                "gpt-4.1-mini",
                "gpt-4.1",
                "gpt-5-mini",
                "gpt-5",
                "gpt-5.1",
                "chatgpt-4o-latest",
                "gpt-4-turbo",
                "gpt-4",
                "openai.gpt-5.5",
                "openai.gpt-5.6-luna",
                "openai.gpt-5.6-sol",
                "openai.gpt-5.6-terra",
                "openai.gpt-6-luna",
                "openai.gpt-6-sol",
                "openai.gpt-6-astra",
                "openai.gpt-6.1-sol",
                "amazon.nova-2-lite-v1:0",
            ],
            str,
            None,
        ]
        | Omit = omit,
        mcp_servers: Optional[Iterable[agent_update_params.McpServer]] | Omit = omit,
        name: Optional[str] | Omit = omit,
        planning_prompt: Optional[str] | Omit = omit,
        system_prompt: Optional[str] | Omit = omit,
        temperature: Optional[float] | Omit = omit,
        tools: Optional[SequenceNotStr[agent_update_params.Tool]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Agent:
        """
        Update an agent configuration

        Args:
          agent_model: The agent model determines the processing mode for Converse requests. The
              Datagrid web app exposes **Ask**, **Extended**, and **Execute** as Converse
              **`chat_mode`** (`llm_router`, `light_agent`, `full_agent`). The values below
              set **`config.agent_model`** (model tier and tool limits)—use both fields when
              mirroring in-app behavior.

              When a `POST /v1/converse` request omits `config.agent_model`, an **Execute**
              turn runs the agent's own agent model. An agent that has none, including the
              default agent used when the request sends no `agent_id`, runs `magpie-3.0`. Set
              `config.agent_model` to `magpie-2.5` to keep a request on Magpie 2.5, unless
              Magpie 3.0 is enabled for the calling user in the Datagrid web app: such a
              request still runs Magpie 3.0.

              **Execute** (full tool use, planning, and multi-step reasoning; aligns with
              **Execute** in the web app / `full_agent`):

              - `magpie-2.5` — Full-agent model — faster, more adaptable, and built to handle
                a broader range of real-world tasks.

              **Retired** (still accepted; the turn runs on Magpie 3.0, and the response shape
              is unchanged):

              - `magpie-2.0`, `magpie-1.1` — Former full-agent models.
              - `magpie-1.1-flash` — Former Extended model. Requests that specify any tool
                other than `semantic_search` are still rejected with a 400 error.

              Agents saved with a retired agent model also run on Magpie 3.0. Magpie 3.0 does
              not use `planning_prompt`.

              **Direct LLM** (no tool execution; **`agent_model` only**—**Ask** in the web app
              is `chat_mode: llm_router`, not `magpie-1.1-flash`):

              - `llm-only` — Runs a direct LLM conversation with no planning or tool calls. A
                400 error will be returned if tools are specified.

              **Magpie 3.0**:

              - `magpie-3.0` — Available on the public Converse API. In-app rollout flags do
                not apply to this request. Configure it with `instructions` and `effort`. When
                set, `instructions` replaces `system_prompt` and `custom_prompt`; it does not
                use `planning_prompt`. An agent created without `agent_model` copies its
                `system_prompt` and `custom_prompt` into `instructions`, so later changes to
                those prompts have no effect.

              Can also accept any custom string value for future model versions.

          corpus: Array of corpus items the agent should use during the converse. When omitted,
              all knowledge is used.

          custom_prompt: Magpie 2.5 field. Use custom prompt to instruct the style and formatting of the
              agent's response. On Magpie 3.0, use `instructions`, which replace this prompt
              when set. Sent in converse `config`, it runs alongside the saved `instructions`
              for that turn.

          description: The description of the agent

          disabled_tools: Array of the agent tools to disable. Disabling is performed after the
              'agent_tools' rules are applied. For example, agent_tools: null and
              disabled_tools: [data_analysis] will enable everything but the data_analysis
              tool. If nothing or [] is provided, nothing is disabled and therefore only the
              agent_tools setting is relevant.

          effort: Magpie 3.0 effort: how much model capability the agent spends on each turn.
              `Low` is the fastest and cheapest, `High` the most capable. Datagrid picks the
              model for the effort from the models available to the teamspace. Magpie 2.5
              ignores it.

              `config.llm_model` on a `POST /v1/converse` request overrides effort: that turn
              runs the requested model. An agent's saved `llm_model` runs only while the agent
              has no effort. A Magpie 3.0 agent created without `agent_model` starts at
              `Medium`. On create and update, omit the field to keep the current value, or
              send `null` to clear it; a value with no available model for the teamspace is
              rejected with a 400 error. On `POST /v1/converse`, `config.effort` applies to
              that turn only, and only when the agent is saved on Magpie 3.0.

          emoji: The emoji of the agent

          instructions: Magpie 3.0 instructions: everything the agent should know about its role, how to
              work, and how to format its answers, in one field. On Magpie 3.0 they replace
              `system_prompt`, `custom_prompt` and `planning_prompt`. Magpie 2.5 ignores them.

              The limit is 65,535 bytes of UTF-8. On create and update, omit the field to keep
              the current value, or send `null` to clear it. On `POST /v1/converse`,
              `config.instructions` applies to that turn only.

          knowledge_ids: Deprecated, use corpus instead. Array of Knowledge IDs the agent should use
              during the converse. When omitted, all knowledge is used.

          llm_model: The LLM used to generate responses. Any id returned by `GET /v1/models` with
              `type: llm` is accepted; the enum lists the ids known when this spec was
              generated. Deprecated Gemini 2.x Flash ids are accepted for backward
              compatibility and automatically run as gemini-3.1-flash-lite.

          mcp_servers: Registered MCP servers to enable for this agent.

          name: The name of the agent

          planning_prompt: Magpie 2.5 only. Define the planning strategy your AI Agent should use when
              breaking down tasks and solving problems. Magpie 3.0 does not use it; put
              planning guidance in `instructions`.

          system_prompt: Magpie 2.5 field. Directs your AI Agent's operational behavior. On Magpie 3.0,
              use `instructions`, which replace this prompt when set. Sent in converse
              `config`, it replaces the saved `instructions` for that turn.

          temperature: Sampling temperature for model output. Lower values are more deterministic;
              higher values are more diverse.

          tools: Array of the agent tools to enable. If not provided, or null is provided -
              default tools of the agent are used. If empty list provided - none of the tools
              are used. When connection_id is set for a tool, it will use that specific
              connection instead of the default one.

              **Structured outputs (Converse):** All `agent_model` values support JSON Schema
              constrained responses via **`text.format`** on the Converse request. Responses
              are validated server-side against the schema and returned as a `json` content
              item; output that cannot be made schema-valid is rejected with a deterministic
              `structured_output_generation_failed` error instead of being returned as a
              success.

              **Tool availability by agent model** (aligned with in-app **Execute** /
              **Extended** / direct LLM; see Converse `chat_mode` for **Ask** vs
              `agent_model`):

              - **Execute** (`magpie-2.5`, `magpie-3.0`, and the retired `magpie-2.0` and
                `magpie-1.1`, which run on Magpie 3.0): All tools below are available.
              - **Retired** `magpie-1.1-flash`: the turn runs on Magpie 3.0, but requests that
                specify any tool other than `semantic_search` are still rejected with a 400
                error.
              - **Direct LLM** (`llm-only`): No tools are executed. Requests specifying tools
                will be rejected with a 400 error.

              Knowledge management tools:

              - data_analysis: Answer statistical or analytical questions like "Show my
                quarterly revenue growth"
              - semantic_search: Search knowledge through natural language queries.
              - agent_memory: Agents can remember experiences, conversations and user
                preferences.
              - schema_info: Helps the Agent understand column names and dataset purpose.
                Avoid disabling
              - table_info: Allow the AI Agent to get information about datasets and schemas
              - create_dataset: Agents respond with data tables
              - charts: Agents render charts inline in the conversation (bar, line, area,
                combo, pie, funnel, gauge, treemap, scorecard).

              Actions:

              - calendar: Allow the Agent to access and make changes to your Google Calendar
              - schedule_recurring_message_tool: Eliminate busywork such as: "Send a summary
                of today's meetings at 5pm on workdays"

              Data processing tools:

              - data_classification: Agents handle queries like "Label these emails as high,
                medium, or low priority"
              - data_extraction: Helps the agent understand data from other tools. Avoid
                disabling
              - image_detection: Extract information from images using AI
              - pdf_extraction: Extraction of information from PDFs using AI

              Enhanced response tools:

              - connect_data: Agents provide buttons to import data in response to queries
                like "Connect Hubspot"
              - download_data: Agents handle queries like "download the table as CSV"

              Web tools:

              - web_search: Agents search the internet, and provide links to their sources
              - fetch_url: Fetch URL content
              - company_prospect_researcher: Agents provide information about companies
              - people_prospect_researcher: Agents provide information about people

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        return await self._patch(
            path_template("/agents/{agent_id}", agent_id=agent_id),
            body=await async_maybe_transform(
                {
                    "agent_model": agent_model,
                    "corpus": corpus,
                    "custom_prompt": custom_prompt,
                    "description": description,
                    "disabled_tools": disabled_tools,
                    "effort": effort,
                    "emoji": emoji,
                    "instructions": instructions,
                    "knowledge_ids": knowledge_ids,
                    "llm_model": llm_model,
                    "mcp_servers": mcp_servers,
                    "name": name,
                    "planning_prompt": planning_prompt,
                    "system_prompt": system_prompt,
                    "temperature": temperature,
                    "tools": tools,
                },
                agent_update_params.AgentUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Agent,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        limit: int | Omit = omit,
        search: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AgentListItem, AsyncCursorIDPage[AgentListItem]]:
        """List agents for the authenticated organization.

        `corpus` and `knowledge_ids` are
        deprecated on this endpoint and still returned from the agent's stored
        selectors. Null means all knowledge. They do not expand tenant datasets and
        tables. Retrieve an agent to read knowledge scope after they are removed from
        list.

        Args:
          after: A cursor to use in pagination. `after` is an object ID that defines your place
              in the list. For example, if you make a list request and receive 100 objects,
              ending with `obj_foo`, your subsequent call can include `after=obj_foo` to fetch
              the next page of the list.

          before: A cursor to use in pagination. `before` is an object ID that defines your place
              in the list. For example, if you make a list request and receive 100 objects,
              starting with `obj_bar`, your subsequent call can include `before=obj_bar` to
              fetch the previous page of the list.

          limit: The limit on the number of objects to return, ranging between 1 and 100.

          search: Optional search string to filter agents by name. Case-insensitive partial match.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/agents",
            page=AsyncCursorIDPage[AgentListItem],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "limit": limit,
                        "search": search,
                    },
                    agent_list_params.AgentListParams,
                ),
            ),
            model=AgentListItem,
        )

    async def delete(
        self,
        agent_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete an agent

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not agent_id:
            raise ValueError(f"Expected a non-empty value for `agent_id` but received {agent_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/agents/{agent_id}", agent_id=agent_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def claim(
        self,
        *,
        claim_token: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentClaimResponse:
        """
        Redeem a `claim_token` from a prior `POST /agents/generate` call to retrieve the
        generated agent template. The token is consumed (single-use). Use the returned
        template to pre-populate the agent creation dialog.

        Args:
          claim_token: The claim token returned from `POST /agents/generate`

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/agents/claim",
            body=await async_maybe_transform({"claim_token": claim_token}, agent_claim_params.AgentClaimParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentClaimResponse,
        )

    async def generate(
        self,
        *,
        prompt: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AgentGenerateResponse:
        """Generate an AI agent configuration from a natural language description.

        Uses the
        same LLM-powered generation as the in-product agent builder. This is a public
        endpoint that does not require authentication. Rate limited to 5 requests per
        day per IP address. The response includes a `claim_token` that can be redeemed
        via `POST /agents/claim` after signing up to persist the agent.

        Args:
          prompt: Natural language description of the agent you want. e.g. "I want an agent that
              helps my sales team answer product questions and draft follow-up emails."

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/agents/generate",
            body=await async_maybe_transform({"prompt": prompt}, agent_generate_params.AgentGenerateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AgentGenerateResponse,
        )


class AgentsResourceWithRawResponse:
    def __init__(self, agents: AgentsResource) -> None:
        self._agents = agents

        self.create = to_raw_response_wrapper(
            agents.create,
        )
        self.retrieve = to_raw_response_wrapper(
            agents.retrieve,
        )
        self.update = to_raw_response_wrapper(
            agents.update,
        )
        self.list = to_raw_response_wrapper(
            agents.list,
        )
        self.delete = to_raw_response_wrapper(
            agents.delete,
        )
        self.claim = to_raw_response_wrapper(
            agents.claim,
        )
        self.generate = to_raw_response_wrapper(
            agents.generate,
        )

    @cached_property
    def automations(self) -> AutomationsResourceWithRawResponse:
        return AutomationsResourceWithRawResponse(self._agents.automations)

    @cached_property
    def event_triggers(self) -> EventTriggersResourceWithRawResponse:
        return EventTriggersResourceWithRawResponse(self._agents.event_triggers)


class AsyncAgentsResourceWithRawResponse:
    def __init__(self, agents: AsyncAgentsResource) -> None:
        self._agents = agents

        self.create = async_to_raw_response_wrapper(
            agents.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            agents.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            agents.update,
        )
        self.list = async_to_raw_response_wrapper(
            agents.list,
        )
        self.delete = async_to_raw_response_wrapper(
            agents.delete,
        )
        self.claim = async_to_raw_response_wrapper(
            agents.claim,
        )
        self.generate = async_to_raw_response_wrapper(
            agents.generate,
        )

    @cached_property
    def automations(self) -> AsyncAutomationsResourceWithRawResponse:
        return AsyncAutomationsResourceWithRawResponse(self._agents.automations)

    @cached_property
    def event_triggers(self) -> AsyncEventTriggersResourceWithRawResponse:
        return AsyncEventTriggersResourceWithRawResponse(self._agents.event_triggers)


class AgentsResourceWithStreamingResponse:
    def __init__(self, agents: AgentsResource) -> None:
        self._agents = agents

        self.create = to_streamed_response_wrapper(
            agents.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            agents.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            agents.update,
        )
        self.list = to_streamed_response_wrapper(
            agents.list,
        )
        self.delete = to_streamed_response_wrapper(
            agents.delete,
        )
        self.claim = to_streamed_response_wrapper(
            agents.claim,
        )
        self.generate = to_streamed_response_wrapper(
            agents.generate,
        )

    @cached_property
    def automations(self) -> AutomationsResourceWithStreamingResponse:
        return AutomationsResourceWithStreamingResponse(self._agents.automations)

    @cached_property
    def event_triggers(self) -> EventTriggersResourceWithStreamingResponse:
        return EventTriggersResourceWithStreamingResponse(self._agents.event_triggers)


class AsyncAgentsResourceWithStreamingResponse:
    def __init__(self, agents: AsyncAgentsResource) -> None:
        self._agents = agents

        self.create = async_to_streamed_response_wrapper(
            agents.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            agents.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            agents.update,
        )
        self.list = async_to_streamed_response_wrapper(
            agents.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            agents.delete,
        )
        self.claim = async_to_streamed_response_wrapper(
            agents.claim,
        )
        self.generate = async_to_streamed_response_wrapper(
            agents.generate,
        )

    @cached_property
    def automations(self) -> AsyncAutomationsResourceWithStreamingResponse:
        return AsyncAutomationsResourceWithStreamingResponse(self._agents.automations)

    @cached_property
    def event_triggers(self) -> AsyncEventTriggersResourceWithStreamingResponse:
        return AsyncEventTriggersResourceWithStreamingResponse(self._agents.event_triggers)
