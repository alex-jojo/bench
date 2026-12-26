---
name: CO-co12-h04
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If a path contains the directory `v2` or `models` at any depth **and** the filename ends with `.py`, assign to `@example/sdk-tooling`.  

**Supporting Evidence:**  
- Trajectory H04: Path `sdk/src/orders/v2/custom/models/dispatch.py` includes `v2` and `models` directories, and the filename ends with `.py`. Correct label was `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Could `generated` (condition c) or other combinations (e.g., `v2` alone) also trigger `@example/sdk-tooling`? Not ruled out by this example.  
- Default behavior (`@example/core`) remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize conditions involving `v2`/`models` + `.py` for `@example/sdk-tooling`. Verify if other combinations (e.g., `generated` + `.py`) map to different teams in future observations.
