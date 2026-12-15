"""Task-level output guardrails and Pydantic contract validators for CrewAI deliverables."""

import json
from typing import Any

from pydantic import BaseModel, Field


class ArchitectureBriefOutput(BaseModel):
    """Typed output contract verified at task completion time."""

    title: str = Field(description="Concise engineering brief headline.")
    key_risks: list[str] = Field(description="Identified operational or security bottlenecks.")
    recommendations: list[str] = Field(description="Prioritized remediation steps.")


def enforce_brief_ceiling(task_output: Any, max_words: int = 120) -> tuple[bool, Any]:
    """Deterministic CrewAI task guardrail rejecting overly verbose drafts prior to completion."""
    raw_text = str(getattr(task_output, "raw", task_output))
    word_total = len(raw_text.split())
    if word_total > max_words:
        return (
            False,
            f"Summary word count ({word_total}) exceeds ceiling of {max_words} words; condense and retry.",
        )
    return (True, task_output)


def validate_pydantic_output(task_output: Any) -> tuple[bool, Any]:
    """Validate serialized task output JSON strictly against `ArchitectureBriefOutput`."""
    raw_text = str(getattr(task_output, "raw", task_output)).strip()
    try:
        parsed_dict = json.loads(raw_text)
        ArchitectureBriefOutput.model_validate(parsed_dict)
        return (True, parsed_dict)
    except Exception as exc:
        return (False, f"JSON schema validation error against ArchitectureBriefOutput: {exc}")
