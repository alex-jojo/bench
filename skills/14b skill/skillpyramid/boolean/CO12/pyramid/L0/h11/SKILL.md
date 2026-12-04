---
name: CO-co12-h11
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` **and** contains a `generated`, `v2`, or `models` directory component, assign to `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/tests/` but lacks those components, assign to `@example/quality`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`. Default to `@example/core`.  

**Observations from H11:**  
- Path starts with `sdk/tests/` (condition 3).  
- Contains `generated` (condition 2).  
- The correct label is `@example/sdk-tooling`, not `@example/quality`.  

**Unresolved Alternatives:**  
- Could `generated` directories always map to `@example/sdk-tooling`?  
- Does `sdk/tests/` with no `generated`/`v2`/`models` map to `@example/quality`?  

**Supporting Trajectory ID:** H11.
