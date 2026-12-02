---
name: CO-co03-h12
description: |
  The correct team for the file path `sdk/src/orders/v1/custom/models/dispatch.ts` is determined by the presence of the `models` directory (condition e), which maps to `@example/quality`.
---

The correct team for the file path `sdk/src/orders/v1/custom/models/dispatch.ts` is determined by the presence of the `models` directory (condition e), which maps to `@example/quality`. 

**Skill Induction:**  
The example shows that when a file path contains a directory named `models`, the team is `@example/quality`. This is the first true condition (e) in the hierarchy, overriding other potential conditions (a, b, c, d, f). The team is determined by the first matching condition in the order: a → b → c/d/e → f (default). 

**Unresolved Alternatives:**  
- If `models` is not present but `generated`, `v2`, or `v1` is present, the team might be `@example/sdk-tooling` or `@example/core`, depending on the exact condition.  
- The filename ending in `.py` (condition f) is not relevant here, as the file ends in `.ts`.  

**Instance-Specific Guidance:**  
- Check for `models` directories in the path to assign `@example/quality`.  
- If `generated`, `v2`, or `v1` is present, further analysis is needed to determine the team.  
- The default team (`@example/core`) applies only if none of the conditions are met.
