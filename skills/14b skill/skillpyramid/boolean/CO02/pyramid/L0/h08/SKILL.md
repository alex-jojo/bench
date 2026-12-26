---
name: CO-co02-h08
description: |
  **Skill:**
---

**Skill:**  
If a file path starts with `sdk/tests/`, assign it to `@example/quality`. This overrides other potential conditions like `generated` or `v2` because the first true condition (b) takes precedence.  

**Supporting Trajectory:**  
- **H08** confirms that paths under `sdk/tests/` (even with nested `generated` or `v2` directories) map to `@example/quality`.  

**Unresolved Alternatives:**  
- The exact mapping of other conditions (e.g., `generated` → `@example/sdk-tooling`, `v2` → `@example/core`) remains untested in this case.  
- No evidence yet links `payments`-related paths to `@example/payments` in this instance.
