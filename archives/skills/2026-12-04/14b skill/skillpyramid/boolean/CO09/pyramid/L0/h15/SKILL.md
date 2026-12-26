---
name: CO-co09-h15
description: |
  **Skill:**
---

**Skill:**  
If a file path contains a directory component named `models` (condition e), assign it to `@example/sdk-tooling`. This is supported by trajectory H15, where the path `sdk/src/orders/v1/custom/models/dispatch.py` included `models` and was incorrectly labeled as `@example/payments`. The correct team for such paths is `@example/sdk-tooling` when conditions a and b are false.  

**Unresolved Alternatives:**  
- The presence of `v2` or `generated` (conditions d/c) could also trigger `@example/sdk-tooling`, but this case only involves `models`.  
- No evidence rules out `@example/core` as a default, but `models` takes precedence here.
