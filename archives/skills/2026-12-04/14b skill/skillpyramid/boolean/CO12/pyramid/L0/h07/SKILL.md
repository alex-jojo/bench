---
name: CO-co12-h07
description: |
  **Skill:**
---

**Skill:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`. This is supported by trajectory **H07**, where the path `sdk/tests/payments/...` triggered this rule.  

**Unresolved Alternatives:**  
- Other conditions (e.g., paths starting with `sdk/tests/` without `payments`, or files in `generated/`/`v2/`/`models/`) may map to other teams, but no evidence is provided here.  
- The presence of `generated`, `v2`, or `models` in the path does not override this rule, as condition **a** takes precedence.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) over other conditions. If **a** is true, use `@example/payments` regardless of other path components.
