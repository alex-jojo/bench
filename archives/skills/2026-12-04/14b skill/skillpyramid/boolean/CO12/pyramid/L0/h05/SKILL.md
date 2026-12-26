---
name: CO-co12-h05
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path starts with `sdk/tests/payments/` (satisfying **a**) and contains at least one of the directories `generated`, `v2`, or `models` (satisfying **c**, **d**, or **e**), the team is **@example/core**. This overrides other potential mappings (e.g., `@example/quality` or `@example/payments`) and is the default when conditions are unmet.

**Key Rule:**  
- If **a** is true (path is in `sdk/src/payments/` or `sdk/tests/payments/`) **AND** **c**, **d**, or **e** is true (any generated, v2, or models directory present at any depth), assign **@example/core**.  
- Otherwise, apply the fallback logic:  
  - If **b** is true (path starts with `sdk/tests/`) and **a** is false, check for **c**, **d**, or **e**. If present, assign **@example/sdk-tooling**; else, **@example/quality**.  
  - If **a** is true and **c**, **d**, or **e** are false, assign **@example/payments**.  

**Unresolved Alternatives:**  
- No evidence yet confirms how `@example/sdk-tooling` is prioritized over `@example/quality` when **b** is true.  
- The role of **f** (`.py` files) remains untested in this instance.  

**Supporting Trajectory:**  
- **H05**: Confirmed that `sdk/tests/payments/...` with `generated` and `models` directories maps to **@example/core**.
