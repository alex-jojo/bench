---
name: CO-co11-h19
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**

If a file path starts with `sdk/src/` and does **not** contain `payments`, `tests`, `generated`, `v2`, or `models` in any directory component, **avoid** using `@example/core` as the label. The example submission `H19` shows that `@example/core` was incorrect for such a path, but the correct label remains unresolved among `@example/payments`, `@example/quality`, or `@example/sdk-tooling`. Further data is needed to distinguish between these alternatives.  

**Unresolved Alternatives:**  
- `@example/payments` (requires `payments` in the directory structure).  
- `@example/quality` (no explicit rule links this to the observed path).  
- `@example/sdk-tooling` (could be inferred if `generated`, `v2`, or `models` were present, but they were not here).  

**Cite:** Example `H19` confirms `@example/core` is invalid for this pattern.
