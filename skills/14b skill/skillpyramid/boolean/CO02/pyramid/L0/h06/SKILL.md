---
name: CO-co02-h06
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/`, assign to `@example/quality`. Otherwise, check if any directory component is `generated`, `v2`, or `models` (in any depth) — assign to `@example/sdk-tooling` if true. If none, check if the directory immediately after `sdk/src/` is `payments` (ignoring filename and deeper `payments` directories) — assign to `@example/payments` if true. Default to `@example/core` otherwise.  

**Supporting Trajectory:**  
- H06: Confirmed that `sdk/tests/...` maps to `@example/quality`.  

**Unresolved Alternatives:**  
- No evidence yet for conflicts between conditions (e.g., a path matching both `sdk/tests/` and `generated`). Prioritize the first true condition as per rules.
