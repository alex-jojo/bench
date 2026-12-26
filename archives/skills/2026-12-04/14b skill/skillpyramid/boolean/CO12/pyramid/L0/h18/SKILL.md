---
name: CO-co12-h18
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.  

**Supporting Evidence:**  
- Trajectory **H18** confirms this: the path `sdk/tests/payments/v2/...` satisfies condition **a** (immediate directory after `sdk/tests/` is `payments`), leading to the correct label `@example/payments`.  

**Unresolved Alternatives:**  
- Could other conditions (e.g., presence of `v2` or `generated`) override this rule? Not in this case, as condition **a** is evaluated first.  
- No evidence yet rules out `@example/quality` or other labels for paths under `payments/`.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) over other factors like `v2` or test files. Use `@example/payments` unless a later condition explicitly contradicts it.
