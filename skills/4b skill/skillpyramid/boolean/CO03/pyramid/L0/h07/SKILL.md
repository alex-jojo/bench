---
name: CO-co03-h07
description: |
  The correct team ownership for the file path `sdk/src/orders/v2/custom/models/dispatch.py` is determined by the presence of the directory `v2` in the path. According to the conditions, if any directory component is exactly `v2`, the team is assigned to `@example/quality`. This matches the correct feedback provided for the observation.
---

The correct team ownership for the file path `sdk/src/orders/v2/custom/models/dispatch.py` is determined by the presence of the directory `v2` in the path. According to the conditions, if any directory component is exactly `v2`, the team is assigned to `@example/quality`. This matches the correct feedback provided for the observation.

**Skill:**  
If the file path contains a directory named `v2` at any depth, the team is `@example/quality`. If the directory after `sdk/src/` is `payments`, the team is `@example/payments`. If any directory is `models`, the team is `@example/sdk-tooling`. Otherwise, the default team is `@example/core`.

**Instance-Specific Guidance:**  
- The presence of `v2` in the path directly maps to `@example/quality`.  
- The absence of `payments`, `generated`, or `models` in the path means the default team (`@example/core`) is used.  

**Unresolved Alternatives:**  
- If `v2` and `models` both appear in the path, the priority is determined by the order of conditions (i.e., `v2` takes precedence over `models`).  
- The default team (`@example/core`) is only used when none of the specific conditions (`a`, `d`, `e`) are met.  

This skill is derived from the example provided and aligns with the feedback mechanism described.
