"""Personalized long-horizon agent memory backed by Mem0 graph storage and CrewAI crews."""

import os
from typing import Any

from crewai import Agent, Crew, Process, Task
from crewai_tools import SerperDevTool
from mem0 import MemoryClient


class Mem0PreferenceAdvisor:
    """Persists user preference traits in Mem0 and injects them into research-enabled Crews."""

    def __init__(self, mem0_api_key: str | None = None) -> None:
        resolved_key = mem0_api_key or os.getenv("MEM0_API_KEY", "")
        self._mem0_sdk = MemoryClient(api_key=resolved_key) if resolved_key else MemoryClient()

    def ingest_dialogue_preferences(
        self,
        subject_id: str,
        dialogue_turns: list[dict[str, str]],
    ) -> None:
        """Persist conversational preference traits into the Mem0 profile for `subject_id`."""
        self._mem0_sdk.add(dialogue_turns, user_id=subject_id)

    def recall_relevant_traits(self, subject_id: str, question: str) -> Any:
        """Retrieve relevant facts previously captured for `subject_id`."""
        return self._mem0_sdk.search(question, user_id=subject_id)

    def run_personalized_briefing(self, subject_id: str, city_target: str) -> str:
        """Execute a personalized concierge crew bound directly to `provider='mem0'` memory."""
        advisor = Agent(
            role="Executive Relocation & Travel Concierge",
            goal="Curate accommodations and itineraries aligned with saved personal profile constraints",
            backstory=(
                "Detail-focused corporate concierge who adapts logistics around recalled diet, "
                "lodging, and accessibility needs."
            ),
            allow_delegation=False,
            memory=True,
            tools=[SerperDevTool()],
        )

        briefing_task = Task(
            description=(
                f"Recommend quiet boutique lodgings, dietary-compliant dining venues, and transit hubs "
                f"in {city_target} honoring the executive's saved preferences."
            ),
            expected_output=f"Personalized hospitality & logistics guide tailored to {city_target}.",
            agent=advisor,
        )

        orchestration = Crew(
            agents=[advisor],
            tasks=[briefing_task],
            process=Process.sequential,
            memory=True,
            memory_config={
                "provider": "mem0",
                "config": {"user_id": subject_id},
            },
        )
        outcome = orchestration.kickoff()
        return str(outcome.raw)

    def demonstrate_dietary_recall(self) -> Any:
        """Sample standalone Mem0 write + recall verification for dietary profile attributes."""
        turns = [
            {"role": "user", "content": "Note that I follow a vegan diet and avoid sesame oil."},
            {
                "role": "assistant",
                "content": "Recorded your vegan preference and sesame exclusion for future dining suggestions.",
            },
        ]
        self.ingest_dialogue_preferences("priya_ops", turns)
        return self.recall_relevant_traits("priya_ops", "Suggest a compliant lunch entrée today.")
