---
name: CO-co09-h11
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/` (condition **b**), assign to `@example/quality`. This is supported by the observation in **H11**, where a `sdk/tests/` path was incorrectly labeled as `@example/payments`, ruling out that label for such paths. Unresolved alternatives include whether deeper directory components (e.g., `models`) might override this, but no evidence exists to confirm that. Default to `@example/quality` for `sdk/tests/` paths unless contradicted by stronger conditions.  

**Unresolved:**  
Whether `models` (fact **e**) or other facts (e.g., **c**, **d**) could override **b** in this instance. No data confirms or denies this.
