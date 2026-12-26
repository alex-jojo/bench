---
name: CO-co04-h01
description: |
  **Skill:**
---

**Skill:**
- **Condition a** takes precedence: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` regardless of later directory names or filename.  
- **Condition b** (path starts with `sdk/tests/`) maps to `@example/quality` only if **not** covered by condition a.  
- **Condition c** (any `generated` directory) maps to `@example/sdk-tooling`.  
- **Default** is `@example/core`.  

**Evidence:**  
- In trajectory **H01**, the path `sdk/tests/payments/...` satisfies **condition a**, so the correct label is `@example/payments`, not `@example/quality` (submitted).  
- This rules out mapping condition b to `@example/quality` when condition a is also true.  

**Unresolved Alternatives:**  
- No evidence yet on how conditions c/d/e map to labels (e.g., `generated` might override condition b).  
- Default behavior remains untested.  

**Guidance:** Always check condition a first. If false, proceed to condition b, then c/d/e, and default.
