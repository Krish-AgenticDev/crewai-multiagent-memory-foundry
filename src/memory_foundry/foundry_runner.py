"""Unified CLI runner dispatching cognitive memory, knowledge, vision, and hierarchical CrewAI suites."""

import argparse

from dotenv import load_dotenv

from memory_foundry.advanced_orchestration.process_patterns import AdvancedOrchestrationSuite
from memory_foundry.knowledge_hub.source_loaders import EnterpriseKnowledgePipeline
from memory_foundry.memory_tiers.cognitive_memory_suite import MemoryLifecycleManager
from memory_foundry.memory_tiers.mem0_personalization import Mem0PreferenceAdvisor
from memory_foundry.vision_crews.quality_inspector import MultimodalInspectionCrew


def build_cli() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="foundry-cli",
        description="Execute modular CrewAI memory, knowledge, multimodal, and orchestration suites.",
    )
    parser.add_argument(
        "--suite",
        choices=("memory", "mem0", "knowledge", "vision", "advanced", "all"),
        default="memory",
        help="Target workflow suite to run.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    load_dotenv()
    args = build_cli().parse_args(argv)

    if args.suite in {"memory", "all"}:
        first_turn, second_turn = MemoryLifecycleManager().verify_cross_turn_recall()
        print("[memory] turn1:", first_turn, "\n[memory] turn2:", second_turn)

    if args.suite in {"mem0", "all"}:
        print("[mem0] recall:", Mem0PreferenceAdvisor().demonstrate_dietary_recall())

    if args.suite in {"knowledge", "all"}:
        answer = EnterpriseKnowledgePipeline().query_grounded_knowledge(
            "How many paid annual leave days do full-time VertexGrid staff receive?"
        )
        print("[knowledge] answer:", answer)

    if args.suite in {"vision", "all"}:
        print("[vision] report:", MultimodalInspectionCrew().inspect_single_asset())

    if args.suite in {"advanced", "all"}:
        out = AdvancedOrchestrationSuite().run_hierarchical_supervisor_crew("Multi-Region Cloud Migration")
        print("[advanced] summary:", out)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
