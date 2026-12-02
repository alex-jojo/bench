---
name: CO-co03-h05
description: |
  The file path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` satisfies **condition e** (a directory component is exactly `models`). This overrides the initial assumption that the path starts with `sdk/tests/` (condition b). The presence of `models` in the directory hierarchy triggers the team mapping for `e`, which maps to `@example/core`.
---

The file path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` satisfies **condition e** (a directory component is exactly `models`). This overrides the initial assumption that the path starts with `sdk/tests/` (condition b). The presence of `models` in the directory hierarchy triggers the team mapping for `e`, which maps to `@example/core`. 

**Skill:**  
If a file path contains a directory named `models` (regardless of depth), the team is `@example/core`. If the path starts with `sdk/tests/` but also contains `models`, `@example/core` takes precedence over `@example/quality`.  

**Instance-specific guidance:**  
- **Condition e** (`models`) overrides condition b (`sdk/tests/`) when both are true.  
- The presence of `models` in the path is the key determinant here, even if the file ends with `.ts` (not `.py`).  
- The default (`@example/core`) applies if none of the conditions are met, but in this case, condition e is explicitly satisfied.  

**Unresolved alternatives:**  
- If `models` were not present, the team would default to `@example/quality` (condition b).  
- The mapping of `models` to `@example/core` is not explicitly defined in the rules, but inferred from the feedback.
