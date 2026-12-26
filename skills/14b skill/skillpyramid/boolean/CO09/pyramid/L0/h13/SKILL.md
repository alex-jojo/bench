---
name: CO-co09-h13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. This takes precedence over other conditions like `generated`, `models`, or `.py` extensions.  

**Evidence:**  
- Trajectory H13: Path `sdk/src/payments/v1/generated/models/refund.py` triggered `@example/payments` via condition **a** (directory after `sdk/src/` is `payments`).  
- Conditions **c** (generated) and **e** (models) were present but irrelevant because **a** was evaluated first.  

**Unresolved Alternatives:**  
- No evidence yet rules out whether `generated`/`models` paths under non-`payments` directories (e.g., `sdk/src/core/models/`) would map to another team.  
- The exact order of conditions (e.g., whether **a** is first) must be preserved for consistency.  

**Future Guidance:**  
Always prioritize condition **a** (payments directory) over other flags. Only apply fallback logic (e.g., `generated`, `models`) if **a** is false.
