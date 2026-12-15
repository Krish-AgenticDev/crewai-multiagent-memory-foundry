"""CrewAI built-in Short-Term, persistent SQLite Long-Term, and Entity memory workflows."""

from typing import Any

from crewai import Agent, Crew, Process, Task
from crewai.memory import EntityMemory, LongTermMemory, ShortTermMemory
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage


class MemoryLifecycleManager:
    """Demonstrates multi-turn recall across STM, persistent SQLite LTM, Entity stores, and memory resets."""

    def __init__(self, sqlite_path: str = "./foundry_ltm_store.db") -> None:
        self._sqlite_path = sqlite_path

    def assemble_cognitive_crew(self, assistant_role: str = "Enterprise Continuity Specialist") -> Crew:
        """Instantiate a memory-enabled Crew with explicit STM, SQLite LTM, and Entity storage."""
        specialist = Agent(
            role=assistant_role,
            goal="Retain cross-session technical decisions, stakeholders, and operational facts",
            backstory="Maintains organizational continuity across multi-turn consultations.",
            memory=True,
        )

        task_spec = Task(
            description="Process stakeholder inquiry cleanly using retained context: {stakeholder_query}",
            expected_output="Context-aware concise response incorporating recalled project facts.",
            agent=specialist,
        )

        return Crew(
            agents=[specialist],
            tasks=[task_spec],
            process=Process.sequential,
            memory=True,
            short_term_memory=ShortTermMemory(),
            long_term_memory=LongTermMemory(storage=LTMSQLiteStorage(db_path=self._sqlite_path)),
            entity_memory=EntityMemory(),
        )

    def verify_cross_turn_recall(self) -> tuple[str, str]:
        """Store an architectural constraint in turn 1 and query persisted memory in turn 2."""
        memory_crew = self.assemble_cognitive_crew()
        first_out = memory_crew.kickoff(
            inputs={"stakeholder_query": "Our primary staging region is europe-west4 and SLA ceiling is 250ms."}
        )
        second_out = memory_crew.kickoff(
            inputs={"stakeholder_query": "Which staging region and latency ceiling did we standardize on?"}
        )
        return str(first_out.raw), str(second_out.raw)

    @staticmethod
    def purge_memory_tier(target_crew: Crew, tier: str = "all") -> None:
        """Reset selective memory buckets (`short`, `long`, `entities`, or `all`)."""
        target_crew.reset_memories(command_type=tier)

    @staticmethod
    def query_entity_store(target_crew: Crew, term: str) -> Any:
        """Search CrewAI internal entity memory store directly if initialized."""
        entity_backend = getattr(target_crew, "_entity_memory", None)
        if entity_backend is None:
            return []
        return entity_backend.search(term)
