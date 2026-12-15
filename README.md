# CrewAI Multi-Agent Memory & Knowledge Foundry

An enterprise **CrewAI Cognitive Orchestration Foundry** unifying multi-tier persistent agent memory (**Mem0** personalization graphs + CrewAI **Short-Term / SQLite Long-Term / Entity** stores), heterogeneous **Knowledge Sources** (`JSON`, `CSV`, `TXT`, Markdown feeds, and custom `BaseKnowledgeSource` adapters), **Multimodal Vision Crews** (`GPT-4o` & `Gemini`), task-level output guardrails, Pydantic structured outputs, async fan-out, and hierarchical supervision.

---

## Executive Overview

Production multi-agent workflows require more than stateless sequential prompts: agents must remember user constraints across sessions, query live heterogeneous organizational datasets cleanly, verify visual evidence, enforce output length/schema invariants, and coordinate hierarchically under human sign-off gates.

**`crewai-multiagent-memory-foundry`** organizes those production patterns cleanly into four modular packages under `src/memory_foundry/`.

---

## Foundry Architecture Topology

```mermaid
flowchart TB
    CLI(["foundry-cli (--suite memory, mem0, knowledge, vision, advanced)"]) --> Suites

    subgraph Suites["src/memory_foundry/ Architecture"]
        direction TB
        Memory["1. memory_tiers/<br/>Mem0PreferenceAdvisor · MemoryLifecycleManager<br/>(Mem0 Cloud + SQLite LTM + STM + Entity)"]
        Knowledge["2. knowledge_hub/<br/>EnterpriseKnowledgePipeline · TelemetryFeedKnowledgeSource<br/>(JSON · CSV · TXT · String · Custom Feed)"]
        Vision["3. vision_crews/<br/>MultimodalInspectionCrew · DirectLangChainVisionProbe<br/>(multimodal=True GPT-4o & Gemini Vision)"]
        Orchestration["4. advanced_orchestration/<br/>enforce_brief_ceiling · ArchitectureBriefOutput<br/>(Guardrails · Async · Callbacks · Process.hierarchical)"]
    end

    Corpus[("enterprise_corpus/<br/>org_topology.json · telemetry_survey.csv<br/>leave_governance.txt · architecture_brief.md")] --> Knowledge
```

---

## Four-Pillar Capability Matrix

| Foundry Domain | Key Classes & Primitives | Operational Pattern |
| --- | --- | --- |
| **Cognitive Memory Tiers** | [`Mem0PreferenceAdvisor`](src/memory_foundry/memory_tiers/mem0_personalization.py), [`MemoryLifecycleManager`](src/memory_foundry/memory_tiers/cognitive_memory_suite.py) | Stores user dietary/operational traits in Mem0 (`memory_config={"provider": "mem0"}`), binds persistent SQLite LTM + Entity stores, and exposes selective `purge_memory_tier()` resets |
| **Heterogeneous Knowledge Hub** | [`EnterpriseKnowledgePipeline`](src/memory_foundry/knowledge_hub/source_loaders.py), [`TelemetryFeedKnowledgeSource`](src/memory_foundry/knowledge_hub/custom_api_source.py) | Connects JSON org topologies, CSV survey datasets, policy text documents, custom `BaseKnowledgeSource` feeds, and optional local Ollama embeddings (`nomic-embed-text`) |
| **Multimodal Vision Crews** | [`MultimodalInspectionCrew`](src/memory_foundry/vision_crews/quality_inspector.py), [`DirectLangChainVisionProbe`](src/memory_foundry/vision_crews/langchain_vision_bridge.py) | Executes single-image & multi-asset quality/compliance audits (`multimodal=True`) across OpenAI GPT-4o and Gemini models |
| **Guarded & Hierarchical Flows** | [`enforce_brief_ceiling`](src/memory_foundry/advanced_orchestration/guardrails_and_schemas.py), [`AdvancedOrchestrationSuite`](src/memory_foundry/advanced_orchestration/process_patterns.py) | Enforces deterministic word-count ceilings, validates `ArchitectureBriefOutput` Pydantic JSON contracts, runs async research tasks with callbacks, and orchestrates `Process.hierarchical` crews with optional human sign-off |

---

## Repository Structure

| Path | Responsibility |
| --- | --- |
| [`src/memory_foundry/memory_tiers/`](src/memory_foundry/memory_tiers/mem0_personalization.py) | Mem0 personalized memory client + CrewAI Short-Term, SQLite Long-Term, and Entity memory managers |
| [`src/memory_foundry/knowledge_hub/`](src/memory_foundry/knowledge_hub/source_loaders.py) | Unified String, TXT, CSV, JSON, Custom Feed (`BaseKnowledgeSource`), and Ollama embedder loaders |
| [`src/memory_foundry/vision_crews/`](src/memory_foundry/vision_crews/quality_inspector.py) | CrewAI multimodal inspection workflows and direct LangChain Gemini vision bridge |
| [`src/memory_foundry/advanced_orchestration/`](src/memory_foundry/advanced_orchestration/process_patterns.py) | Task guardrails, Pydantic contract validators, callbacks, async tasks, and hierarchical supervision |
| [`src/memory_foundry/foundry_runner.py`](src/memory_foundry/foundry_runner.py) | CLI entrypoint (`foundry-cli --suite <name>`) orchestrating every workflow |
| [`enterprise_corpus/`](enterprise_corpus/org_topology.json) | VertexGrid Systems sample organization topology JSON, telemetry CSV, leave policy TXT, and Q4 architecture brief |
| [`architecture/`](architecture/01-cognitive-memory-tiers.md) | Engineering notes covering memory isolation, knowledge loaders, and guarded hierarchical execution |

---

## Quickstart

```bash
# 1. Initialize Python environment and install package + dependencies
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -e .

# 2. Configure API credentials
cp .env.template .env           # Populate OPENAI_API_KEY, GEMINI_API_KEY, SERPER_API_KEY, MEM0_API_KEY

# 3. Execute targeted foundry suites via CLI
python -m memory_foundry.foundry_runner --suite memory
python -m memory_foundry.foundry_runner --suite knowledge
python -m memory_foundry.foundry_runner --suite vision
python -m memory_foundry.foundry_runner --suite advanced
```
