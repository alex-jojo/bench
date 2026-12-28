---
name: CO-co02-h17
description: |
  The correct team for the file path `sdk/src/payments/v2/custom/models/refund.py` is determined by the presence of the `v2` directory in the path. According to the feedback, the submitted label `@example/core` was correct, indicating that the presence of `v2` (condition d) overrides the `payments` module (condition a).
---

The correct team for the file path `sdk/src/payments/v2/custom/models/refund.py` is determined by the presence of the `v2` directory in the path. According to the feedback, the submitted label `@example/core` was correct, indicating that the presence of `v2` (condition d) overrides the `payments` module (condition a). 

**Skill Induction:**  
If a file path contains a directory named `v2` at any depth, the team is assigned `@example/core`. This overrides the default `@example/payments` module determined by the `payments` directory. The presence of `v2` takes precedence over `payments` in this context. 

**Instance-Specific Guidance:**  
- **Condition Check Order:** The conditions are evaluated in the order: `a` (payments module), then `d` (v2 directory), then `b` (tests). If `v2` is present, the team is `@example/core`.  
- **Unresolved Alternative:** If `v2` is not present but `models` is in the path, the team could be `@example/core` or `@example/sdk-tooling` depending on the exact rules, but the example confirms `v2` directly maps to `@example/core`.  

**Markdown Skill:**  
```markdown  
If the file path contains a directory named `v2` at any depth, assign the team `@example/core`. Otherwise, check for the `payments` directory (assign `@example/payments`) or default to `@example/core` if no conditions are met.  
```
