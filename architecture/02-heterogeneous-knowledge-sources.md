# 02 — Heterogeneous Knowledge Sources

[`EnterpriseKnowledgePipeline`](../src/memory_foundry/knowledge_hub/source_loaders.py) grounds CrewAI agents across five source types simultaneously:

- **Inline & Policy Text**: `StringKnowledgeSource` and `TextFileKnowledgeSource` (`leave_governance.txt`).
- **Tabular & Semi-Structured Data**: `CSVKnowledgeSource` (`telemetry_survey.csv`) and `JSONKnowledgeSource` (`org_topology.json`).
- **Custom Python Adapters**: [`TelemetryFeedKnowledgeSource`](../src/memory_foundry/knowledge_hub/custom_api_source.py) subclasses `BaseKnowledgeSource`, implementing `load_content()` and `add()` to ingest arbitrary Markdown/API feeds and swap embedders cleanly (`use_local_ollama_embedder=True`).
