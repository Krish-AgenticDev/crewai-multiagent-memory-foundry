"""CrewAI patterns for callbacks, async tasks, hierarchical supervision, and human-in-the-loop review."""

from typing import Any

from crewai import Agent, Crew, LLM, Process, Task

from memory_foundry.advanced_orchestration.guardrails_and_schemas import (
    ArchitectureBriefOutput,
    enforce_brief_ceiling,
)


def emit_completion_webhook(task_result: Any) -> None:
    """Callback invoked automatically when a guarded task completes."""
    preview = str(getattr(task_result, "raw", task_result))[:120]
    print(f"[callback] Task finished; preview='{preview}...'")


class AdvancedOrchestrationSuite:
    """Demonstrates guarded outputs, async fan-out, hierarchical managers, and human checkpoints."""

    def __init__(self, worker_model: str = "openai/gpt-4o-mini", manager_model: str = "openai/gpt-4o") -> None:
        self._worker_llm = LLM(model=worker_model, temperature=0.2)
        self._manager_llm = LLM(model=manager_model, temperature=0.1)

    def run_guarded_briefing_crew(self, initiative: str) -> Any:
        """Execute a Crew enforcing `enforce_brief_ceiling`, `output_pydantic`, and completion callback."""
        architect = Agent(
            role="Cloud Systems Analyst",
            goal="Draft concise risk-aware technical architecture assessments",
            backstory="Distills complex distributed infrastructure trade-offs cleanly.",
            llm=self._worker_llm,
        )

        risk_brief_task = Task(
            description=f"Evaluate operational risks and remediations for {initiative}.",
            expected_output="JSON payload matching ArchitectureBriefOutput under 120 words.",
            agent=architect,
            guardrail=enforce_brief_ceiling,
            output_pydantic=ArchitectureBriefOutput,
            callback=emit_completion_webhook,
        )

        guarded_crew = Crew(agents=[architect], tasks=[risk_brief_task], process=Process.sequential)
        return guarded_crew.kickoff()

    def run_hierarchical_supervisor_crew(self, initiative: str, human_signoff: bool = False) -> str:
        """Coordinate specialist analyst and editor under `Process.hierarchical` management."""
        metric_analyst = Agent(
            role="Reliability Benchmark Analyst",
            goal="Compile concrete empirical metrics and latency observations",
            backstory="Collects systems performance facts accurately.",
            llm=self._worker_llm,
        )
        editor = Agent(
            role="Technical Briefing Editor",
            goal="Synthesize concise stakeholder briefings from benchmark notes",
            backstory="Produces clear executive advisories.",
            llm=self._worker_llm,
        )

        gather_task = Task(
            description=f"Collect three operational metrics relevant to {initiative}.",
            expected_output="Three structured metric observations.",
            agent=metric_analyst,
            async_execution=True,
        )
        edit_task = Task(
            description="Compile benchmark observations into an executive readiness brief.",
            expected_output="Short executive readiness summary.",
            agent=editor,
            context=[gather_task],
            human_input=human_signoff,
        )

        supervisor_crew = Crew(
            agents=[metric_analyst, editor],
            tasks=[gather_task, edit_task],
            process=Process.hierarchical,
            manager_llm=self._manager_llm,
        )
        return str(supervisor_crew.kickoff(inputs={"initiative": initiative}).raw)
