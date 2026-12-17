# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import date
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo
from ..tool_name import ToolName
from ..tool_param import ToolParam

__all__ = [
    "ConverseConverseParams",
    "PromptInputItemList",
    "PromptInputItemListContentInputMessageContentList",
    "PromptInputItemListContentInputMessageContentListInputText",
    "PromptInputItemListContentInputMessageContentListInputFile",
    "PromptInputItemListContentInputMessageContentListInputSecret",
    "PromptInputItemListContentInputMessageContentListInputKnowledge",
    "PromptInputItemListContentInputMessageContentListInputPage",
    "AgentRouting",
    "AgentRoutingAuto",
    "AgentRoutingManual",
    "AgentRoutingManualTarget",
    "AgentRoutingManualTargetAgentConfigWithID",
    "AgentRoutingManualTargetAgentConfigWithIDCorpus",
    "AgentRoutingManualTargetAgentConfigWithIDCorpusCorpusKnowledgeItem",
    "AgentRoutingManualTargetAgentConfigWithIDCorpusCorpusPageItem",
    "AgentRoutingManualTargetAgentConfigWithIDDisabledTool",
    "AgentRoutingManualTargetAgentConfigWithIDMcpServer",
    "AgentRoutingManualTargetAgentConfigWithIDTool",
    "AgentRoutingOrchestrator",
    "Config",
    "ConfigAgentTool",
    "ConfigCorpus",
    "ConfigCorpusCorpusKnowledgeItem",
    "ConfigCorpusCorpusPageItem",
    "ConfigDisabledAgentTool",
    "ConfigDisabledTool",
    "ConfigMcpServer",
    "ConfigTool",
    "Skill",
    "Text",
    "User",
]


class ConverseConverseParams(TypedDict, total=False):
    prompt: Required[Union[str, Iterable[PromptInputItemList]]]
    """A text prompt to send to the agent."""

    agent_id: Optional[str]
    """The ID of the agent that should be used for the converse.

    When omitted and a `conversation_id` is provided, the conversation's existing
    agent assignments are preserved. When omitted without a `conversation_id`, a new
    conversation is created with the default agent.
    """

    agent_routing: Optional[AgentRouting]
    """Determines how the API routes the converse request to an agent."""

    chat_mode: Optional[Literal["auto", "full_agent", "light_agent", "llm_router"]]
    """Controls how the agent processes the request for this turn.

    Matches the chat mode selector in the Datagrid web app: **Execute**
    (`full_agent`), **Extended** (`light_agent`), **Ask** (`llm_router`). Ask uses
    the agent path with Magpie 2.5 and Ask-specific prompt guidance. When omitted,
    the request inherits the conversation's persisted `chat_mode`; new conversations
    default to **Execute** (`full_agent`). When set to `auto`, the request also runs
    as **Execute** (`full_agent`); Auto is currently accepted for compatibility but
    does not predict Ask, Extended, or Execute per message. When set to a concrete
    mode, that concrete mode is used directly. When `config.agent_model` is omitted,
    Execute runs the agent's own agent model, or `magpie-3.0` when the agent has
    none. Extended runs on Magpie 3.0 with the same tools as Execute, unless
    `config.agent_model` sets a model that is not retired, such as `magpie-2.5`.
    """

    config: Optional[Config]
    """Override the agent config for this converse call.

    This is applied as a partial override.
    """

    conversation_id: Optional[str]
    """The ID of the present conversation to use.

    If it's not provided - a new conversation will be created.
    """

    current_view_content: Optional[str]
    """
    A datagrid file URI pointing to content the user is currently viewing on screen
    (e.g., a web page, document, or dashboard rendered as markdown). The agent uses
    this context to resolve ambiguous queries like 'what is this about?' or 'review
    this'. The content is automatically summarized and made available to the agent.
    """

    enable_checkpoints: Optional[bool]
    """
    Conversation-scoped opt-in for Magpie 3.0 interactive checkpoints
    (`open_checkpoint` / `update_checkpoint`) on JWT-authenticated API turns,
    emitting `checkpoint` SSE events (and `checkpoints` in non-streaming responses).
    Persisted when the conversation is created and inherited on follow-up turns;
    rejected with 400 for API-key callers, non-API channels (such as mobile
    streaming or MCP turns), or if changed on an existing conversation.
    """

    generate_citations: Optional[bool]
    """Determines whether the response should include citations.

    When enabled, the agent will generate citations for factual statements.
    """

    generate_title: Optional[bool]
    """Determines whether generated_title metadata should be included.

    Defaults to false. generated_title is emitted only when this flag is explicitly
    true.
    """

    include_steps: Optional[bool]
    """
    When set to false, tool call, reasoning step and delegation events are omitted
    from SSE streams. Non-streaming responses always include the tool_calls and
    reasoning fields (as null when empty).
    """

    reference_date: Annotated[Union[str, date, None], PropertyInfo(format="iso8601")]
    """Optional deterministic reference date override in YYYY-MM-DD format.

    Must be a real calendar date (for example, rejects impossible dates like
    2026-02-31). When set, the agent treats this date as today for relative date
    resolution and date context rendering.
    """

    secret_ids: Optional[SequenceNotStr[str]]
    """Array of secret ID's to be included in the context.

    The secret value will be appended to the prompt but not stored in conversation
    history.
    """

    skill_ids: Optional[SequenceNotStr[str]]
    """Array of skill IDs to force-activate for this turn.

    Each ID must refer to an account-shared or builtin skill reachable by the API
    key's teamspace. User-scoped (private) skills are not accessible from API keys.
    Deduped and merged with `slash_keys` before the turn begins. Maximum 32 entries.
    Returns 400 if any ID is unresolved, disabled, or out of scope.
    """

    skills: Iterable[Skill]
    """Request-scoped skills made available to the agent for this turn only.

    They form the turn's skill catalogue and are selected by the agent (Magpie 2.5
    planner) or read from its workspace (Magpie 3.0) — they are not force-applied,
    so supplying a skill does not guarantee the agent follows its procedure. Each
    entry is a discriminated union on `type`. Only `inline` is supported today;
    `skill_reference` is reserved for a future release. Inline skills are never
    persisted.

    Omitting `skills` keeps the agent's account-scoped skill catalogue. An empty
    array (`[]`) isolates the turn — no skills. A non-empty array uses only the
    supplied inline skills.
    """

    slash_keys: Optional[SequenceNotStr[str]]
    """Array of slash-key tokens (e.g.

    `"budget-check"` or `"/rfi-triage"`) to force-activate for this turn. Leading
    slashes are stripped. Resolved account-shared → builtin in precedence order.
    Deduped and merged with `skill_ids` before the turn begins. Maximum 32 entries.
    Returns 400 if any token cannot be resolved to an enabled, reachable skill.
    """

    stream: Optional[bool]
    """Determines the response type of the converse.

    Response is the Server-Sent Events if stream is set to true.
    """

    text: Optional[Text]
    """
    Contains the format property used to specify the structured output schema
    (`text.format`). Structured output is supported for all `agent_model` values and
    `chat_mode` settings when `text.format` is provided (same JSON Schema mechanism
    everywhere). **Ask** in the web app maps to `chat_mode: llm_router`; `auto`
    currently maps to **Execute** (`full_agent`).
    """

    user: Optional[User]
    """User information override for converse calls.

    All fields are optional - only provided fields will override the default user
    information.
    """


class PromptInputItemListContentInputMessageContentListInputText(TypedDict, total=False):
    """A text input to the model."""

    text: Required[str]
    """The text input to the model."""

    type: Required[Literal["input_text"]]
    """The type of the input item. Always `input_text`."""


class PromptInputItemListContentInputMessageContentListInputFile(TypedDict, total=False):
    """A file input to the model."""

    file_id: Required[str]
    """The ID of the file to be sent to the model."""

    type: Required[Literal["input_file"]]
    """The type of the input item. Always `input_file`."""


class PromptInputItemListContentInputMessageContentListInputSecret(TypedDict, total=False):
    """A secret input to the model."""

    secret_id: Required[str]
    """The ID of the secret to be sent to the model."""

    type: Required[Literal["input_secret"]]
    """The type of the input item. Always `input_secret`."""


class PromptInputItemListContentInputMessageContentListInputKnowledge(TypedDict, total=False):
    """A knowledge reference input to the model.

    This references knowledge by ID. The knowledge will be made accessible to the agent, and will be included in the prompt provided to the agent. The position of this reference relative to other text of the input impact the agent's interpretation.
    """

    knowledge_id: Required[str]
    """The ID of the knowledge to be referenced."""

    type: Required[Literal["input_knowledge"]]
    """The type of the input item. Always `input_knowledge`."""


class PromptInputItemListContentInputMessageContentListInputPage(TypedDict, total=False):
    """A page reference input to the model.

    This references a page by ID. The page, and all knowledge under it, will be made accessible to the agent, and a reference to the page will be included in the prompt provided to the agent. The position of this reference relative to other text of the input will impact the agent's interpretation.
    """

    page_id: Required[str]
    """The ID of the page to be referenced."""

    type: Required[Literal["input_page"]]
    """The type of the input item. Always `input_page`."""


PromptInputItemListContentInputMessageContentList: TypeAlias = Union[
    PromptInputItemListContentInputMessageContentListInputText,
    PromptInputItemListContentInputMessageContentListInputFile,
    PromptInputItemListContentInputMessageContentListInputSecret,
    PromptInputItemListContentInputMessageContentListInputKnowledge,
    PromptInputItemListContentInputMessageContentListInputPage,
]


class PromptInputItemList(TypedDict, total=False):
    """
    A message input to the model with a role indicating instruction following `agent` role are presumed to have been generated by the model in previous interactions.
    """

    content: Required[Union[str, Iterable[PromptInputItemListContentInputMessageContentList]]]
    """Text, file or secret input to the agent."""

    role: Required[Literal["user"]]
    """The role of the message input. Always `user`."""

    type: Literal["message"]
    """The type of the message input. Always `message`."""


class AgentRoutingAuto(TypedDict, total=False):
    """The API automatically selects the best agent from the entire Teamspace."""

    mode: Required[Literal["auto"]]
    """The API selects the best agent from the entire Teamspace."""


class AgentRoutingManualTargetAgentConfigWithIDCorpusCorpusKnowledgeItem(TypedDict, total=False):
    knowledge_id: Required[str]
    """The ID of the knowledge to include in the corpus."""

    type: Required[Literal["knowledge"]]
    """The type of the corpus item. Always 'knowledge' for knowledge items."""


class AgentRoutingManualTargetAgentConfigWithIDCorpusCorpusPageItem(TypedDict, total=False):
    page_id: Required[str]
    """The ID of the page to include in the corpus."""

    type: Required[Literal["page"]]
    """The type of the corpus item. Always 'page' for page items."""


AgentRoutingManualTargetAgentConfigWithIDCorpus: TypeAlias = Union[
    AgentRoutingManualTargetAgentConfigWithIDCorpusCorpusKnowledgeItem,
    AgentRoutingManualTargetAgentConfigWithIDCorpusCorpusPageItem,
]

AgentRoutingManualTargetAgentConfigWithIDDisabledTool: TypeAlias = Union[ToolName, ToolParam]


class AgentRoutingManualTargetAgentConfigWithIDMcpServer(TypedDict, total=False):
    server_id: Required[str]

    credential_id: Optional[str]


AgentRoutingManualTargetAgentConfigWithIDTool: TypeAlias = Union[ToolName, ToolParam]


class AgentRoutingManualTargetAgentConfigWithID(TypedDict, total=False):
    agent_id: str
    """The ID of the agent to use for routing."""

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

    corpus: Optional[Iterable[AgentRoutingManualTargetAgentConfigWithIDCorpus]]
    """Array of corpus items the agent should use during the converse.

    When omitted, all knowledge is used.
    """

    custom_prompt: Optional[str]
    """Magpie 2.5 field.

    Use custom prompt to instruct the style and formatting of the agent's response.
    On Magpie 3.0, use `instructions`, which replace this prompt when set. Sent in
    converse `config`, it runs alongside the saved `instructions` for that turn.
    """

    disabled_tools: Optional[SequenceNotStr[AgentRoutingManualTargetAgentConfigWithIDDisabledTool]]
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

    mcp_servers: Optional[Iterable[AgentRoutingManualTargetAgentConfigWithIDMcpServer]]
    """Registered MCP servers to enable for this agent."""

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

    tools: Optional[SequenceNotStr[AgentRoutingManualTargetAgentConfigWithIDTool]]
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


AgentRoutingManualTarget: TypeAlias = Union[str, AgentRoutingManualTargetAgentConfigWithID]


class AgentRoutingManual(TypedDict, total=False):
    """The API selects the best agent from the specific list you provide."""

    mode: Required[Literal["manual"]]
    """The API selects the best agent from the specific list you provide."""

    targets: Required[SequenceNotStr[AgentRoutingManualTarget]]
    """Limit the selection pool to these specific agents.

    Each item may be an agent ID string or an inline agent config object.
    """


class AgentRoutingOrchestrator(TypedDict, total=False):
    """
    The Teamspace's orchestrator answers the turn and delegates parts of it to specialist agents. The response reports the orchestrator as `agent_id`. A conversation started in this mode stays with the orchestrator when a later turn sends only `conversation_id`. Only a personal conversation can be continued in this mode. The orchestrator cannot be named as `agent_id` or as a `manual` target.
    """

    mode: Required[Literal["orchestrator"]]
    """The Teamspace's orchestrator answers and delegates to specialist agents."""


AgentRouting: TypeAlias = Union[AgentRoutingAuto, AgentRoutingManual, AgentRoutingOrchestrator]

ConfigAgentTool: TypeAlias = Union[ToolName, ToolParam]


class ConfigCorpusCorpusKnowledgeItem(TypedDict, total=False):
    knowledge_id: Required[str]
    """The ID of the knowledge to include in the corpus."""

    type: Required[Literal["knowledge"]]
    """The type of the corpus item. Always 'knowledge' for knowledge items."""


class ConfigCorpusCorpusPageItem(TypedDict, total=False):
    page_id: Required[str]
    """The ID of the page to include in the corpus."""

    type: Required[Literal["page"]]
    """The type of the corpus item. Always 'page' for page items."""


ConfigCorpus: TypeAlias = Union[ConfigCorpusCorpusKnowledgeItem, ConfigCorpusCorpusPageItem]

ConfigDisabledAgentTool: TypeAlias = Union[ToolName, ToolParam]

ConfigDisabledTool: TypeAlias = Union[ToolName, ToolParam]


class ConfigMcpServer(TypedDict, total=False):
    server_id: Required[str]

    server_label: Required[str]
    """A unique label to identify this MCP server. Used for tool namespacing."""

    server_url: Required[str]
    """The HTTPS URL of the MCP streamable HTTP endpoint."""

    type: Required[Literal["inline_mcp"]]
    """The type of MCP server configuration.

    Use 'inline_mcp' for server configs passed directly in the request.
    """

    authorization: Optional[str]
    """
    Value sent in the `Authorization` header when calling the MCP server (e.g.,
    'Bearer <token>').
    """

    credential_id: Optional[str]

    server_description: Optional[str]
    """Optional description of what this MCP server provides."""


ConfigTool: TypeAlias = Union[ToolName, ToolParam]


class Config(TypedDict, total=False):
    """Override the agent config for this converse call.

    This is applied as a partial override.
    """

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

    agent_tools: Optional[SequenceNotStr[ConfigAgentTool]]
    """Deprecated, use tools instead"""

    corpus: Optional[Iterable[ConfigCorpus]]
    """Array of corpus items the agent should use during the converse.

    When omitted, all knowledge is used.
    """

    custom_prompt: Optional[str]
    """Magpie 2.5 field.

    Use custom prompt to instruct the style and formatting of the agent's response.
    On Magpie 3.0, use `instructions`, which replace this prompt when set. Sent in
    converse `config`, it runs alongside the saved `instructions` for that turn.
    """

    disabled_agent_tools: Optional[SequenceNotStr[ConfigDisabledAgentTool]]
    """Deprecated, use disabled_tools instead.

    If not provided - no tools are disabled.
    """

    disabled_tools: Optional[SequenceNotStr[ConfigDisabledTool]]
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

    mcp_servers: Optional[Iterable[ConfigMcpServer]]
    """**BETA**: This feature is in beta and the schema may change.

    Array of MCP (Model Context Protocol) server configurations to enable for this
    converse call. Each MCP server provides additional tools that the agent can use
    during the conversation.

    Datagrid handles the full MCP lifecycle automatically: `initialize`,
    `notifications/initialized`, then `tools/list` / `tools/call` with
    `MCP-Session-Id` and `MCP-Protocol-Version` headers.
    """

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

    tools: Optional[SequenceNotStr[ConfigTool]]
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


class Skill(TypedDict, total=False):
    """A skill supplied as complete Markdown for this request only.

    Added to the turn's catalogue as an agent-selectable skill; not force-applied.
    """

    content: Required[str]
    """
    The complete skill definition as Markdown: YAML front-matter (`skill_id`,
    `skill_name`, `category`, `slash_key`, `description`, `required_tools`,
    `preferred_tools`) followed by the procedure body. Parsed server-side with the
    canonical skill Markdown loader.
    """

    type: Required[Literal["inline"]]


class Text(TypedDict, total=False):
    """
    Contains the format property used to specify the structured output schema (`text.format`).
    Structured output is supported for all `agent_model` values and `chat_mode` settings when `text.format` is provided (same JSON Schema mechanism everywhere). **Ask** in the web app maps to `chat_mode: llm_router`; `auto` currently maps to **Execute** (`full_agent`).
    """

    format: object
    """Constrain the Converse response to the provided JSON Schema.

    The agent's output is **validated server-side against this schema**: a
    conforming result is returned as structured content, while non-conforming output
    (missing required fields, invalid enum values, or disallowed properties) is
    converted into an application-level error payload rather than returned as a
    structured success.

    On success the structured result is returned as a `json` content item with the
    value already parsed (no `JSON.parse` required), alongside a JSON-string `text`
    content item kept for backward compatibility with callers that read
    `content[0].text`. When the agent cannot produce schema-valid JSON, no `json`
    item is returned — a `text` content item carries a deterministic error object
    instead:
    `{ "error": { "code": "structured_output_generation_failed", "message": "..." } }`.

    ```javascript
    const exampleJsonSchema = {
      $id: "movie_info",
      title: "movie_info",
      type: "object",
      properties: {
        name: {
          type: "string",
          description: "The name of the movie",
        },
        director: {
          type: "string",
          description: "The director of the movie",
        },
        release_year: {
          type: "number",
          description: "The year the movie was released",
        },
      },
      required: ["name", "director", "release_year"],
      additionalProperties: false,
    };

    const response = await datagrid.converse({
      prompt: "What movie won best picture at the 2001 oscars?",
      text: { format: exampleJsonSchema },
    });

    // Structured output is returned as a `json` content item (already
    // parsed); `content[0].text` still holds the JSON string for
    // backward compatibility.
    const jsonPart = response.content.find((part) => part.type === "json");
    const movie = jsonPart?.json;
    // => { name: "Gladiator", director: "Ridley Scott", release_year: 2000 }
    ```
    """


class User(TypedDict, total=False):
    """User information override for converse calls.

    All fields are optional - only provided fields will override the default user information.
    """

    email: Optional[str]
    """Override the user's email for this converse call."""

    first_name: Optional[str]
    """Override the user's first name for this converse call."""

    last_name: Optional[str]
    """Override the user's last name for this converse call."""
