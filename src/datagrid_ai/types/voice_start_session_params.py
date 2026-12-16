# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

from .._types import SequenceNotStr

__all__ = ["VoiceStartSessionParams", "Config", "User", "VoiceConfig"]


class VoiceStartSessionParams(TypedDict, total=False):
    agent_id: Optional[str]
    """The ID of the agent to use for a direct-agent voice conversation.

    Ignored when voice_mode is orchestrator.
    """

    allow_delegation: Optional[bool]
    """
    Orchestrator sessions only: set false to disable specialist delegation tools for
    the session. Ignored for direct-agent sessions.
    """

    audio_transport: Optional[Literal["binary"]]
    """
    Set to `binary` to exchange audio as raw PCM binary WebSocket frames instead of
    base64 inside JSON `audio` messages. Binary audio is in use only when `started`
    carries `audio_transport: binary`; do not send binary frames before then.
    Omitted or unrecognized values keep JSON audio.
    """

    config: Optional[Config]
    """
    Override the agent config for this voice session. Only prompt overrides are
    supported — voice sessions always use Gemini Live, so LLM model, agent model,
    planning prompt, and tool settings are not applicable. Prompt overrides fully
    replace the agent's stored values for this session only and are never persisted;
    empty or whitespace-only values are treated as omitted.
    """

    conversation_id: Optional[str]
    """The ID of an existing conversation to continue.

    If not provided, a new conversation will be created. If the id cannot be
    resolved, the session start fails with the `conversation_not_found` error code
    rather than silently creating a new conversation.
    """

    discard_if_empty: Optional[bool]
    """
    When true and this session creates a brand-new conversation (no conversation_id
    was provided), that conversation is discarded if the session ends without any
    message ever being sent. Has no effect when continuing an existing conversation.
    Disabled by default.
    """

    ephemeral: Optional[bool]
    """
    When true, the session is ephemeral and will not save messages to conversation
    history.
    """

    file_ids: Optional[SequenceNotStr[str]]
    """Array of file IDs to attach to the voice conversation."""

    initial_context: Optional[str]
    """Optional context text for the voice session.

    When provided, the AI will start by briefly explaining this content before
    listening for user input.
    """

    initial_message: Optional[str]
    """Optional initial user message.

    When provided, the system greeting is skipped and the AI responds directly to
    this text (e.g. a suggested prompt). Takes precedence over initial_context.
    """

    knowledge_ids: Optional[SequenceNotStr[str]]
    """Array of knowledge IDs to make accessible to the agent."""

    page_ids: Optional[SequenceNotStr[str]]
    """Array of page IDs to make accessible to the agent.

    The page and all knowledge under it will be accessible.
    """

    secret_ids: Optional[SequenceNotStr[str]]
    """Array of secret IDs to include in the context."""

    user: Optional[User]
    """User information override for converse calls.

    All fields are optional - only provided fields will override the default user
    information.
    """

    voice_config: Optional[VoiceConfig]
    """Voice session configuration options."""

    voice_mode: Optional[Literal["orchestrator", "direct_agent"]]
    """
    Controls whether the session uses the voice orchestrator, with delegation tools,
    or talks directly to a specific agent. Defaults to orchestrator when agent_id is
    omitted and direct_agent when agent_id is provided.
    """


class Config(TypedDict, total=False):
    """
    Override the agent config for this voice session.
    Only prompt overrides are supported — voice sessions always use Gemini Live,
    so LLM model, agent model, planning prompt, and tool settings are not applicable.
    Prompt overrides fully replace the agent's stored values for this session only
    and are never persisted; empty or whitespace-only values are treated as omitted.
    """

    custom_prompt: Optional[str]
    """Custom instructions for the AI Agent during the voice session."""

    system_prompt: Optional[str]
    """Directs your AI Agent's operational behavior during the voice session.

    Replaces the agent's stored system prompt for this session only.
    """

    voice_prompt: Optional[str]
    """Voice-specific instructions (tone, pacing, speaking style).

    Replaces the agent's stored voice instructions for this session only. Not
    persisted.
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


class VoiceConfig(TypedDict, total=False):
    """Voice session configuration options."""

    input_transcription: Optional[bool]
    """Enable transcription of user input audio. Default: true."""

    language: Optional[str]
    """BCP-47 tag for the client's locale (e.g.

    'en-US'). Used as the transcription language hint when the agent has no
    configured language; without it the provider detects the language per utterance
    and can transcribe speech in an unexpected script. The agent's configured
    language takes precedence.
    """

    output_transcription: Optional[bool]
    """Enable transcription of agent output audio. Default: true."""

    segment_max_duration_ms: Optional[float]
    """Maximum duration in milliseconds of a buffered segment before force-commit.

    Default: 60000 (1 minute).
    """

    silence_commit_ms: Optional[float]
    """
    Silence in the agent's audio, in milliseconds, before the buffered conversation
    segment is committed to history. Does not decide when the user's turn ends; see
    turn_end_mode. Default: 2000 (2 seconds).
    """

    silence_discard_ratio: Optional[float]
    """Discard a segment if this fraction (0-1) of its audio is silence.

    Default: 0.9 (90% silence threshold).
    """

    silence_timeout: Optional[bool]
    """
    When true, the server closes the connection after the client has been
    continuously sending audio frames below the speech-detection threshold for 60
    seconds. Frames are still required — a fully muted microphone (no frames sent)
    pauses the countdown. Disabled by default.
    """

    silent_start: Optional[bool]
    """When true, skip the launch greeting and start directly in listening mode.

    Disabled by default.
    """

    turn_end_mode: Optional[Literal["server", "client"]]
    """Controls how user audio turns close.

    'server' uses the existing RMS and silence timer. 'client' disables that timer
    and requires an explicit end_turn message after each utterance.
    """

    voice_preset: Optional[str]
    """Voice preset to use (e.g., 'sage', 'nova', 'spark').

    If not provided, uses the agent's configured voice preset or the default.
    """
