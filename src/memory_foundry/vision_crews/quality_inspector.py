"""Multimodal CrewAI inspection workflows supporting GPT-4o and Gemini vision providers."""

import os

from crewai import Agent, Crew, LLM, Task


class MultimodalInspectionCrew:
    """Runs single-image engineering QA audits and multi-asset visual batch descriptions."""

    SAMPLE_HARDWARE_IMAGE_URL = "https://example.com/telemetry/board-inspection-sample.jpg"
    BATCH_IMAGE_URLS: tuple[str, ...] = (
        "https://example.com/telemetry/rack-cabling-audit.jpg",
        "https://example.com/telemetry/cooling-manifold.jpg",
        "https://example.com/telemetry/power-distribution-unit.jpg",
    )

    def __init__(self, provider: str = "gemini") -> None:
        if provider == "openai":
            self._vision_llm = LLM(model="gpt-4o", api_key=os.getenv("OPENAI_API_KEY", ""))
        else:
            self._vision_llm = LLM(model="gemini/gemini-2.5-flash", api_key=os.getenv("GEMINI_API_KEY", ""))

    def build_vision_auditor(self) -> Agent:
        """Create a CrewAI visual analyst with automatic `multimodal=True` image tooling."""
        return Agent(
            role="Hardware & Facility Vision Auditor",
            goal="Examine equipment photography for assembly integrity, safety risks, and compliance",
            backstory="Principal reliability inspector specializing in automated visual QA checks.",
            multimodal=True,
            llm=self._vision_llm,
        )

    def inspect_single_asset(self, asset_url: str = SAMPLE_HARDWARE_IMAGE_URL) -> str:
        """Execute a structured three-point material and safety audit against `asset_url`."""
        auditor = self.build_vision_auditor()
        visual_audit_task = Task(
            description=(
                f"Examine the hardware photograph at {asset_url} and assess:\n"
                "1. Physical surface finish and structural alignment\n"
                "2. Visible connector or component anomalies\n"
                "3. Environmental safety compliance markers"
            ),
            expected_output="Structured engineering defect and compliance report.",
            agent=auditor,
        )
        qa_crew = Crew(agents=[auditor], tasks=[visual_audit_task])
        return str(qa_crew.kickoff().raw)

    def inspect_asset_batch(self, urls: tuple[str, ...] = BATCH_IMAGE_URLS) -> str:
        """Dispatch parallel visual assessment tasks across multiple facility photography URLs."""
        auditor = self.build_vision_auditor()
        batch_tasks = [
            Task(
                description=f"Inspect facility image {img_url} and document equipment status concisely.",
                expected_output="Concise equipment condition summary.",
                agent=auditor,
            )
            for img_url in urls
        ]
        batch_qa_crew = Crew(agents=[auditor], tasks=batch_tasks)
        return str(batch_qa_crew.kickoff().raw)
