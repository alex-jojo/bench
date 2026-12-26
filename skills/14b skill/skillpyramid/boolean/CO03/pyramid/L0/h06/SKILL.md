---
name: CO-co03-h06
description: |
  **Skill:**
---

**Skill:**  
If a file path contains the directory component `generated` (at any depth), assign it to `@example/sdk-tooling`. This overrides other conditions like `sdk/tests/` or `.py` extensions.  

**Observations from H06:**  
- Path includes `generated`, satisfying condition c.  
- Submission of `@example/quality` was incorrect, confirming that `generated` maps to `@example/sdk-tooling` rather than `quality`.  

**Unresolved Alternatives:**  
- No evidence yet rules out `@example/core` for `.ts` files or `@example/payments` for non-`generated` paths.  
- Further examples are needed to confirm if `v2` or `models` directories (conditions d/e) influence team assignments.  

**Instance-Specific Guidance:**  
Prioritize `generated` directories for `@example/sdk-tooling`. Avoid assuming `@example/quality` for `sdk/src/` paths unless explicitly under `sdk/tests/`.
