---
name: CO-co07-h15
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to **@example/payments**. This overrides other factors like `generated`, `v1`, or test files.  

**Supporting Trajectory:**  
- **H15** confirms that `sdk/tests/payments/...` triggers condition **a** (directory after `sdk/tests/` is `payments`), mapping to **@example/payments**, not **@example/quality**.  

**Unresolved Alternatives:**  
- No evidence yet rules out other conditions (e.g., `generated` or `v1` directories) overriding **a** in edge cases. Further data needed to confirm **a** is strictly prioritized.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) over other path components like `generated`, `v1`, or test file extensions.
