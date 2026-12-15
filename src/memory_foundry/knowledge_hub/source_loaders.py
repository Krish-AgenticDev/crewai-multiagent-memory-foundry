"""Multi-format CrewAI knowledge grounding across inline strings, TXT, CSV, JSON, and custom embedders."""

from pathlib import Path
from typing import Any

from crewai import Agent, Crew, LLM, Process, Task
from crewai.knowledge.source.csv_knowledge_source import CSVKnowledgeSource
from crewai.knowledge.source.json_knowledge_source import JSONKnowledgeSource
from crewai.knowledge.source.string_knowledge_source import StringKnowledgeSource
from crewai.knowledge.source.text_file_knowledge_source import TextFileKnowledgeSource

from memory_foundry.knowledge_hub.custom_api_source import TelemetryFeedKnowledgeSource

CORPUS_ROOT = Path(__file__).resolve().parent.parent.parent.parent / "enterprise_corpus"


class EnterpriseKnowledgePipeline:
    """Assembles CrewAI agents backed by structured JSON, CSV, plain-text, inline, and custom feeds."""

    def __init__(self, llm_model: str = "openai/gpt-4o-mini") -> None:
        self._llm = LLM(model=llm_model, temperature=0.0)

    def build_source_catalog(self) -> list[Any]:
        """Instantiate all four heterogeneous CrewAI knowledge connectors."""
        return [
            StringKnowledgeSource(
                content="VertexGrid enforces mandatory TLS 1.3 and workload mTLS across all production services."
            ),
            TextFileKnowledgeSource(file_paths=[str(CORPUS_ROOT / "leave_governance.txt")]),
            CSVKnowledgeSource(file_paths=[str(CORPUS_ROOT / "telemetry_survey.csv")]),
            JSONKnowledgeSource(file_paths=[str(CORPUS_ROOT / "org_topology.json")]),
            TelemetryFeedKnowledgeSource(
                feed_label="q4-architecture-notes",
                records=[(CORPUS_ROOT / "architecture_brief.md").read_text(encoding="utf-8")],
            ),
        ]

    def query_grounded_knowledge(
        self,
        question: str,
        use_local_ollama_embedder: bool = False,
    ) -> str:
        """Execute a knowledge-grounded Crew over multi-format organizational files."""
        expert = Agent(
            role="Organizational Knowledge Strategist",
            goal="Answer operational policy, survey, and topology questions from grounded corporate artifacts",
            backstory="Audits internal documentation, structured datasets, and engineering feeds cleanly.",
            llm=self._llm,
        )

        inquiry_task = Task(
            description="Respond accurately to: {inquiry_text}",
            expected_output="Concise, cited factual explanation anchored strictly in loaded knowledge sources.",
            agent=expert,
        )

        crew_kwargs: dict[str, Any] = {
            "agents": [expert],
            "tasks": [inquiry_task],
            "process": Process.sequential,
            "knowledge_sources": self.build_source_catalog(),
        }
        if use_local_ollama_embedder:
            crew_kwargs["embedder"] = {
                "provider": "ollama",
                "config": {"model": "nomic-embed-text"},
            }

        runner = Crew(**crew_kwargs)
        grounded_outcome = runner.kickoff(inputs={"inquiry_text": question})
        return str(grounded_outcome.raw)
