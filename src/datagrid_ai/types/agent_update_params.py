# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .tool_name import ToolName
from .tool_param import ToolParam

__all__ = [
    "AgentUpdateParams",
    "Corpus",
    "CorpusCorpusKnowledgeItem",
    "CorpusCorpusPageItem",
    "DisabledTool",
    "McpServer",
    "Tool",
]


class AgentUpdateParams(TypedDict, total=False):
    agent_model: Union[
        Literal[
            "magpie-1.1", "magpie-1.1-flash", "magpie-2.0", "magpie-2.5", "magpie-2.5-flash", "magpie-3.0", "llm-only"
        ],
        str,
        None,
    ]
    """The agent model determines the processing mode for Converse requests.

    The Datagrid web app exposes **Ask**, **Extended**, and **Execute** as Converse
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
    """

    corpus: Optional[Iterable[Corpus]]
    """Array of corpus items the agent should use during the converse.

    When omitted, all knowledge is used.
    """

    custom_prompt: Optional[str]
    """Magpie 2.5 field.

    Use custom prompt to instruct the style and formatting of the agent's response.
    On Magpie 3.0, use `instructions`, which replace this prompt when set. Sent in
    converse `config`, it runs alongside the saved `instructions` for that turn.
    """

    description: Optional[str]
    """The description of the agent"""

    disabled_tools: Optional[SequenceNotStr[DisabledTool]]
    """Array of the agent tools to disable.

    Disabling is performed after the 'agent_tools' rules are applied. For example,
    agent_tools: null and disabled_tools: [data_analysis] will enable everything but
    the data_analysis tool. If nothing or [] is provided, nothing is disabled and
    therefore only the agent_tools setting is relevant.
    """

    effort: Optional[Literal["Low", "Medium", "High"]]
    """Magpie 3.0 effort: how much model capability the agent spends on each turn.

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
    """

    emoji: Optional[str]
    """The emoji of the agent"""

    instructions: Optional[str]
    """
    Magpie 3.0 instructions: everything the agent should know about its role, how to
    work, and how to format its answers, in one field. On Magpie 3.0 they replace
    `system_prompt`, `custom_prompt` and `planning_prompt`. Magpie 2.5 ignores them.

    The limit is 65,535 bytes of UTF-8. On create and update, omit the field to keep
    the current value, or send `null` to clear it. On `POST /v1/converse`,
    `config.instructions` applies to that turn only.
    """

    knowledge_ids: Optional[SequenceNotStr[str]]
    """Deprecated, use corpus instead.

    Array of Knowledge IDs the agent should use during the converse. When omitted,
    all knowledge is used.
    """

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
    """The LLM used to generate responses.

    Any id returned by `GET /v1/models` with `type: llm` is accepted; the enum lists
    the ids known when this spec was generated. Deprecated Gemini 2.x Flash ids are
    accepted for backward compatibility and automatically run as
    gemini-3.1-flash-lite.
    """

    mcp_servers: Optional[Iterable[McpServer]]
    """Registered MCP servers to enable for this agent."""

    name: Optional[str]
    """The name of the agent"""

    planning_prompt: Optional[str]
    """Magpie 2.5 only.

    Define the planning strategy your AI Agent should use when breaking down tasks
    and solving problems. Magpie 3.0 does not use it; put planning guidance in
    `instructions`.
    """

    system_prompt: Optional[str]
    """Magpie 2.5 field.

    Directs your AI Agent's operational behavior. On Magpie 3.0, use `instructions`,
    which replace this prompt when set. Sent in converse `config`, it replaces the
    saved `instructions` for that turn.
    """

    temperature: Optional[float]
    """Sampling temperature for model output.

    Lower values are more deterministic; higher values are more diverse.
    """

    tools: Optional[SequenceNotStr[Tool]]
    """Array of the agent tools to enable.

    If not provided, or null is provided - default tools of the agent are used. If
    empty list provided - none of the tools are used. When connection_id is set for
    a tool, it will use that specific connection instead of the default one.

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
    """


class CorpusCorpusKnowledgeItem(TypedDict, total=False):
    knowledge_id: Required[str]
    """The ID of the knowledge to include in the corpus."""

    type: Required[Literal["knowledge"]]
    """The type of the corpus item. Always 'knowledge' for knowledge items."""


class CorpusCorpusPageItem(TypedDict, total=False):
    page_id: Required[str]
    """The ID of the page to include in the corpus."""

    type: Required[Literal["page"]]
    """The type of the corpus item. Always 'page' for page items."""


Corpus: TypeAlias = Union[CorpusCorpusKnowledgeItem, CorpusCorpusPageItem]

DisabledTool: TypeAlias = Union[ToolName, ToolParam]


class McpServer(TypedDict, total=False):
    server_id: Required[str]

    credential_id: Optional[str]


Tool: TypeAlias = Union[ToolName, ToolParam]
