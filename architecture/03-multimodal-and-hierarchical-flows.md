# 03 — Multimodal Vision & Guarded Hierarchical Flows

- **Multimodal Vision (`vision_crews/`)**: Combines CrewAI `multimodal=True` image inspection (`MultimodalInspectionCrew`) with direct LangChain multipart testing (`DirectLangChainVisionProbe`) across OpenAI GPT-4o and Gemini vision models.
- **Guardrails & Supervision (`advanced_orchestration/`)**: Pairs deterministic word-count (`enforce_brief_ceiling`) and Pydantic (`validate_pydantic_output`) task guardrails with async research fan-out (`async_execution=True`), completion hooks (`emit_completion_webhook`), human sign-off gates (`human_input=True`), and `Process.hierarchical` supervision.
