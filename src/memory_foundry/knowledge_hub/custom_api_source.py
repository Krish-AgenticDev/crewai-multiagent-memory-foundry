"""Extensible CrewAI BaseKnowledgeSource subclass synthesizing live API/feed records into vector chunks."""

from typing import Any

from crewai.knowledge.source.base_knowledge_source import BaseKnowledgeSource
from pydantic import Field


class TelemetryFeedKnowledgeSource(BaseKnowledgeSource):
    """Custom knowledge source fetching operational release notes for RAG grounding."""

    feed_label: str = Field(default="platform-release-feed")
    records: list[str] = Field(default_factory=list)

    def load_content(self) -> dict[Any, str]:
        """Materialize external or synthetic feed entries into a keyed content dictionary."""
        joined = "\n".join(self.records) if self.records else (
            "Release v2.8 enabled signed OCI container digests and automated rollback checks."
        )
        return {self.feed_label: joined}

    def add(self) -> None:
        """Chunk and save normalized feed documents into the attached CrewAI vector store."""
        content_map = self.load_content()
        for source_key, body_text in content_map.items():
            slices = self._chunk_text(body_text)
            self.chunks.extend(slices)
        self._save_documents()
