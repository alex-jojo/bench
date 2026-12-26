---
name: CO-co05-h18
description: |
  **Skill:**
---

**Skill:**  
If a path contains any `generated`, `v2`, or `models` directory at any depth, assign to `@example/core`. Otherwise, if the path starts with `sdk/tests/`, assign to `@example/quality`. If the filename ends with `.py`, assign to `@example/sdk-tooling`. Default to `@example/payments`.  

**Observation Support:**  
- Trajectory H18 confirms that paths with `generated` and `v2` (e.g., `sdk/src/orders/v2/generated/...`) map to `@example/core` (correct feedback).  
- Unresolved alternatives: The presence of `.py` (condition f) is not tested here, but the order of conditions implies it is evaluated after `generated`, `v2`, or `models`.
