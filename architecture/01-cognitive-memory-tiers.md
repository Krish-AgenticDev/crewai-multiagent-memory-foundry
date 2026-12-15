# 01 — Cognitive Memory Tiers

[`memory_tiers/`](../src/memory_foundry/memory_tiers/mem0_personalization.py) implements two complementary memory layers:

1. **CrewAI Native Memory Stack (`MemoryLifecycleManager`)**:
   - **Short-Term Memory (`ShortTermMemory`)**: Maintains session-level vector recall across consecutive tasks.
   - **Long-Term Memory (`LTMSQLiteStorage`)**: Persists task execution outcomes across restarts inside `./foundry_ltm_store.db`.
   - **Entity Memory (`EntityMemory`)**: Indexes extracted stakeholders, regions, and constraints cleanly, with granular resets via `purge_memory_tier(crew, tier="short"|"long"|"entities"|"all")`.
2. **Mem0 User Graph Memory (`Mem0PreferenceAdvisor`)**:
   - Stores explicit user constraints (`ingest_dialogue_preferences`) keyed by `subject_id` in Mem0 Cloud and injects `memory_config={"provider": "mem0", "config": {"user_id": subject_id}}` into CrewAI execution.
