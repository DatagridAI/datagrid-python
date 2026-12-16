# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import Annotated, TypeAlias

from .._utils import PropertyInfo
from .agentic_automation import AgenticAutomation
from .app_event_agentic_automation import AppEventAgenticAutomation

__all__ = ["AnyAgenticAutomation"]

AnyAgenticAutomation: TypeAlias = Annotated[
    Union[AgenticAutomation, AppEventAgenticAutomation], PropertyInfo(discriminator="kind")
]
