---
name: CO-co04-h12
description: |
  **Skill:**
---

**Skill:**  
If a file path contains the directory component `generated` at any depth, assign it to `@example/sdk-tooling`. This overrides other conditions like `v1` or `codecs` in the path. The presence of `generated` indicates auto-generated code, which is typically managed by the SDK tooling team.  

**Evidence:**  
- Trajectory H12: Path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` includes `generated`, but was incorrectly labeled `@example/quality`.  
- Unresolved: Whether `v1` or `codecs` could override `generated` in other scenarios (not tested here).  

**Default fallback:** If none of the conditions apply, use `@example/core`.
