# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, Annotated, TypeAlias

from pydantic import Field as FieldInfo

from ..._utils import PropertyInfo
from ..._models import BaseModel

__all__ = [
    "Message",
    "Citation",
    "CitationSource",
    "CitationSourceField",
    "Content",
    "ContentMessageContentText",
    "ContentMessageContentJson",
    "ContentMessageContentVoice",
    "ContentMessageContentVoiceAudioClip",
    "ContentMessageContentVoiceAudioClipParticipant",
    "ContentMessageContentVoiceTimelineEvent",
    "ContentMessageContentVoiceTimelineEventCitation",
    "ContentMessageContentVoiceTimelineEventCitationSource",
    "ContentMessageContentVoiceTimelineEventCitationSourceField",
    "ContentMessageContentFile",
    "ContentMessageContentAction",
    "ContentMessageContentActionAction",
    "Credits",
]


class CitationSourceField(BaseModel):
    label: str
    """Human-readable field label (e.g. "Due Date")."""

    value: str
    """Human-readable field value (e.g. "2025-09-14")."""


class CitationSource(BaseModel):
    confirmations: List[str]
    """An array of text snippets from the source that confirm the citation."""

    source_name: str
    """Name of the source."""

    type: Literal["image", "pdf_page", "record", "web_search", "sql_query_result", "action"]

    external_url: Optional[str] = None
    """Origin-system deep-link for the source (e.g.

    an `app.procore.com` universal link), when one exists. Unlike `source_uri`, it
    is never overridden by the signed Datagrid file URI, so clients can offer an
    "open in source" action.
    """

    fields: Optional[List[CitationSourceField]] = None
    """record only.

    Backend-normalized, render-ready structured fields promoted from the record row
    (due date, ball-in-court, assignee, revision, type, vendor, scope, …). Excludes
    `status`, which is surfaced on its own.
    """

    item_type: Optional[str] = None
    """record / pdf_page only.

    Procore tool type of the underlying record (e.g. "rfi_headers",
    "submittal_logs"), read from the indexed Procore item type on the source row;
    present only for sources ingested from Procore. Lets clients render a reliable
    type label (RFI, Submittal, Observation, …) without parsing the deep-link URL.
    """

    page_number: Optional[int] = None
    """pdf_page only.

    1-based page number within the source document. Omitted when the page is
    unknown; never `0`.
    """

    source_id: Optional[str] = None
    """
    Id of the source when Datagrid holds one (dataset id, or data-lake item id for
    file-backed `pdf_page`). Omitted for `pdf_page` sources with no Datagrid-backed
    file.
    """

    source_uri: Optional[str] = None
    """URI of the source.

    For file-backed sources this is the in-app target (signed Datagrid file URI when
    available); use `external_url` for the origin-system deep-link. For `pdf_page`
    sources with no Datagrid file, this is the origin-system deep-link and matches
    `external_url`; locate the page with `page_number`.
    """

    status: Optional[str] = None
    """record only.

    Primary status value for the record (e.g. "Open", "Pending Review"), surfaced
    separately from `fields` so clients can render a status chip.
    """

    status_category: Optional[Literal["open", "closed", "in_progress", "custom"]] = None
    """record only.

    Locale-stable status bucket from the source mapped field (`mapped_to_status`),
    never parsed from the display `status` string. `open`, `closed`, and
    `in_progress` map to semantic fills; `custom` and omission both mean a default
    gray fill.
    """

    status_color: Optional[str] = None
    """record only.

    Source-system color for the record status (hex or named token), when the indexed
    row carries one. Omitted when absent. Clients must not invent a color from
    `status`.
    """

    thumbnail_url: Optional[str] = None
    """record only.

    Preview image URL from the indexed row (e.g. a Drawings thumbnail). Omitted when
    the row has none.
    """


class Citation(BaseModel):
    citation: str
    """The text snippet from the response that is being cited."""

    sources: List[CitationSource]
    """Array of sources that support this citation."""


class ContentMessageContentText(BaseModel):
    """Text content for a message."""

    text: str
    """The text content of the message."""

    type: Literal["text"]


class ContentMessageContentJson(BaseModel):
    """JSON content for structured-output responses."""

    json_: object = FieldInfo(alias="json")
    """The JSON value produced by the agent."""

    type: Literal["json"]


class ContentMessageContentVoiceAudioClipParticipant(BaseModel):
    """Participant who spoke in this clip."""

    id: str

    type: Literal["user", "agent"]


class ContentMessageContentVoiceAudioClip(BaseModel):
    """A single audio clip from a voice message."""

    id: str
    """Unique identifier for the audio clip file.

    Use this ID with the files API to download the audio content.
    """

    audio_uri: str
    """Datagrid file URI for the audio file (WAV format)."""

    duration_ms: float
    """Duration of this audio clip in milliseconds."""

    participant: ContentMessageContentVoiceAudioClipParticipant
    """Participant who spoke in this clip."""

    start_time_ms: float
    """
    Start time of this clip relative to the beginning of the voice message, in
    milliseconds.
    """


class ContentMessageContentVoiceTimelineEventCitationSourceField(BaseModel):
    label: str
    """Human-readable field label (e.g. "Due Date")."""

    value: str
    """Human-readable field value (e.g. "2025-09-14")."""


class ContentMessageContentVoiceTimelineEventCitationSource(BaseModel):
    confirmations: List[str]
    """An array of text snippets from the source that confirm the citation."""

    source_name: str
    """Name of the source."""

    type: Literal["image", "pdf_page", "record", "web_search", "sql_query_result", "action"]

    external_url: Optional[str] = None
    """Origin-system deep-link for the source (e.g.

    an `app.procore.com` universal link), when one exists. Unlike `source_uri`, it
    is never overridden by the signed Datagrid file URI, so clients can offer an
    "open in source" action.
    """

    fields: Optional[List[ContentMessageContentVoiceTimelineEventCitationSourceField]] = None
    """record only.

    Backend-normalized, render-ready structured fields promoted from the record row
    (due date, ball-in-court, assignee, revision, type, vendor, scope, …). Excludes
    `status`, which is surfaced on its own.
    """

    item_type: Optional[str] = None
    """record / pdf_page only.

    Procore tool type of the underlying record (e.g. "rfi_headers",
    "submittal_logs"), read from the indexed Procore item type on the source row;
    present only for sources ingested from Procore. Lets clients render a reliable
    type label (RFI, Submittal, Observation, …) without parsing the deep-link URL.
    """

    page_number: Optional[int] = None
    """pdf_page only.

    1-based page number within the source document. Omitted when the page is
    unknown; never `0`.
    """

    source_id: Optional[str] = None
    """
    Id of the source when Datagrid holds one (dataset id, or data-lake item id for
    file-backed `pdf_page`). Omitted for `pdf_page` sources with no Datagrid-backed
    file.
    """

    source_uri: Optional[str] = None
    """URI of the source.

    For file-backed sources this is the in-app target (signed Datagrid file URI when
    available); use `external_url` for the origin-system deep-link. For `pdf_page`
    sources with no Datagrid file, this is the origin-system deep-link and matches
    `external_url`; locate the page with `page_number`.
    """

    status: Optional[str] = None
    """record only.

    Primary status value for the record (e.g. "Open", "Pending Review"), surfaced
    separately from `fields` so clients can render a status chip.
    """

    status_category: Optional[Literal["open", "closed", "in_progress", "custom"]] = None
    """record only.

    Locale-stable status bucket from the source mapped field (`mapped_to_status`),
    never parsed from the display `status` string. `open`, `closed`, and
    `in_progress` map to semantic fills; `custom` and omission both mean a default
    gray fill.
    """

    status_color: Optional[str] = None
    """record only.

    Source-system color for the record status (hex or named token), when the indexed
    row carries one. Omitted when absent. Clients must not invent a color from
    `status`.
    """

    thumbnail_url: Optional[str] = None
    """record only.

    Preview image URL from the indexed row (e.g. a Drawings thumbnail). Omitted when
    the row has none.
    """


class ContentMessageContentVoiceTimelineEventCitation(BaseModel):
    citation: str
    """The text snippet from the response that is being cited."""

    sources: List[ContentMessageContentVoiceTimelineEventCitationSource]
    """Array of sources that support this citation."""


class ContentMessageContentVoiceTimelineEvent(BaseModel):
    """
    A single event from a voice session timeline, representing a transcript turn, citation, tool-call status update, or an attached file.
    """

    timestamp_ms: float
    """Timestamp offset from the start of the voice session, in milliseconds."""

    type: Literal["transcript", "citation", "tool_call_status", "attachment"]
    """The type of timeline event."""

    citations: Optional[List[ContentMessageContentVoiceTimelineEventCitation]] = None
    """Citations for this event. Present when type is 'citation'."""

    file_id: Optional[str] = None
    """Identifier of the attached file, as returned by the files endpoint.

    Retrieve its bytes from `/v1/files/{file_id}/content`. Present when type is
    'attachment'.
    """

    filename: Optional[str] = None
    """Original name of the attached file.

    Present when type is 'attachment', and only when the file was uploaded with a
    name.
    """

    media_type: Optional[str] = None
    """Media type of the attached file, for example `image/jpeg`.

    Present when type is 'attachment'.
    """

    role: Optional[Literal["user", "agent"]] = None
    """The role of the participant for this event."""

    status: Optional[Literal["started", "completed", "failed"]] = None
    """Tool-call status for this event. Present when type is 'tool_call_status'."""

    text: Optional[str] = None
    """Plain text transcript for this turn. Present when type is 'transcript'."""

    tool_call_id: Optional[str] = None
    """
    Server-generated id shared by the started, completed, and failed events of one
    call. Present when type is 'tool_call_status'. Optional on events recorded
    before this field existed.
    """

    tool_name: Optional[str] = None
    """Name of the tool whose status changed. Present when type is 'tool_call_status'."""

    turn_index: Optional[float] = None
    """Identifies the conversational turn this event belongs to.

    Every 'transcript' and 'citation' event produced by the same turn shares one
    value, so a citation can be grouped with the transcripts it came from without
    relying on the order events appear in. On 'tool_call_status', this is the turn
    the call started in; a later completed or failed event keeps that value even if
    the session has moved on. Absent on events recorded before this field existed,
    and on the 'attachment' type; fall back to event order in those cases.
    """


class ContentMessageContentVoice(BaseModel):
    """Voice content for a message."""

    audio_clips: List[ContentMessageContentVoiceAudioClip]
    """Array of audio clips with timestamps for synchronized playback."""

    duration_ms: Optional[float] = None
    """Total duration of the voice message in milliseconds."""

    transcript: str
    """User transcript of the voice message."""

    type: Literal["voice"]

    agent_transcript: Optional[str] = None
    """Agent transcript of the voice message (for agent role messages)."""

    timeline_events: Optional[List[ContentMessageContentVoiceTimelineEvent]] = None
    """
    Per-turn transcript, citation, tool-call status, and attachment events in
    chronological order. Each entry includes a timestamp offset from the start of
    the voice session. Present only for voice sessions that recorded timeline data.
    """


class ContentMessageContentFile(BaseModel):
    """File attachment content for a message.

    Represents a file that was uploaded as part of the user's message.
    """

    file_id: str
    """The ID of the attached file.

    Use this ID with the files API to download the file content.
    """

    type: Literal["input_file"]


class ContentMessageContentActionAction(BaseModel):
    """
    A staged human-in-the-loop confirmPayload action recorded on a conversation message, carrying its current lifecycle status.
    """

    copilot_id: str
    """Copilot that owns the persisted payload.

    The specialist id when a specialist prepared the panel, otherwise the responding
    `agent_id`.
    """

    explanation: str
    """Agent explanation of the staged action."""

    payload_id: str
    """ID of the persisted ActionPayload, scoped by `copilot_id` rather than
    `agent_id`.

    Reviewing, submitting, or cancelling a staged payload is supported for
    first-party clients only and is not exposed in the public API.
    """

    status: Literal["staging", "complete", "cancelled"]
    """
    Current lifecycle status of the persisted ActionPayload: `staging` while
    awaiting review, `complete` after an approved execution, or `cancelled` when
    discarded.
    """

    title: str
    """Human-readable action title shown on the review sheet."""

    tool_id: str
    """
    Tool identifier that produced the staged payload (for example an MCP create tool
    id).
    """

    type: Literal["confirmPayload"]


class ContentMessageContentAction(BaseModel):
    """A human-in-the-loop action panel staged on an agent message."""

    action: ContentMessageContentActionAction
    """
    A staged human-in-the-loop confirmPayload action recorded on a conversation
    message, carrying its current lifecycle status.
    """

    type: Literal["action"]


Content: TypeAlias = Annotated[
    Union[
        ContentMessageContentText,
        ContentMessageContentJson,
        ContentMessageContentVoice,
        ContentMessageContentFile,
        ContentMessageContentAction,
    ],
    PropertyInfo(discriminator="type"),
]


class Credits(BaseModel):
    """Credit consumption for this converse turn.

    `null` for user-role messages and when retrieving messages from conversation history.
    """

    consumed: float
    """The number of credits consumed by the operation."""


class Message(BaseModel):
    """The `conversation.message` object represents a message in a conversation."""

    id: str
    """The message identifier."""

    agent_id: str
    """The ID of the agent that sent or responded to the message."""

    citations: Optional[List[Citation]] = None
    """Array of citations that provide sources for factual statements in the response.

    Each citation includes the referenced text and its sources.
    """

    content: List[Content]
    """Contents of the message."""

    conversation_id: str
    """The ID of the conversation the message belongs to."""

    created_at: datetime
    """The ISO string for when the message was created."""

    credits: Optional[Credits] = None
    """Credit consumption for this converse turn.

    `null` for user-role messages and when retrieving messages from conversation
    history.
    """

    object: Literal["conversation.message"]
    """The object type, which is always `conversation.message`."""

    role: Literal["user", "agent"]
    """The role of the message sender - either 'user' or 'agent'."""
