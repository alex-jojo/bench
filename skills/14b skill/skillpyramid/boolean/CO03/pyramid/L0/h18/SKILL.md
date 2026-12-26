---
name: CO-co03-h18
description: |
  **Skill:**
---

**Skill:**  
If a file path contains the directory `models` (condition e), the team is `@example/core`, not `@example/sdk-tooling`. This overrides the presence of `.py` (condition f) and other factors.  

**Observations from H18:**  
- Path: `sdk/src/orders/v1/custom/models/dispatch.py`  
- `models` is present (e = true), triggering the third condition.  
- The submitted `@example/sdk-tooling` was incorrect because the presence of `models` maps to `@example/core`.  

**Unresolved Alternatives:**  
- No evidence rules out other conditions (e.g., `v2` or `generated`), but `models` is explicitly present.  
- The default `@example/sdk-tooling` only applies if none of the conditions are met.  

**Instance-Specific Guidance:**  
Prioritize directory components (`models`, `v2`, `generated`) over filename extensions (`.py`) when determining ownership.
