---
name: CO-co11-h03
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`. This is confirmed by trajectory **H03**, where the path `sdk/tests/payments/v2/...` satisfies condition **a** (immediate directory after `sdk/tests/` is `payments`) and correctly maps to `@example/payments`.  

**Unresolved Alternatives:**  
- Other paths under `sdk/tests/` (but not `payments`) might map to `@example/quality` or `@example/sdk-tooling`, but this is untested.  
- The presence of `v2` or `generated` directories (conditions **d** or **c**) may influence other cases, but no evidence exists here.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). If false, evaluate subsequent conditions (e.g., `sdk/tests/` alone for `@example/quality`). Default to `@example/core` if none apply.
