---
name: CO-co12-h19
description: |
  The file path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies **condition c** (a directory component is exactly `generated`). Since this is the first true condition in the ordered evaluation, the team is determined by this rule.
---

The file path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies **condition c** (a directory component is exactly `generated`). Since this is the first true condition in the ordered evaluation, the team is determined by this rule. 

**Skill:**  
If a directory component is `generated`, the team is `@example/core`. If none of the conditions apply, the default is `@example/sdk-tooling`.  

**Feedback:**  
The submitted label `@example/sdk-tooling` was incorrect. The correct team is `@example/core` based on the presence of the `generated` directory.  

**Unresolved Alternative:**  
If `generated` is part of a larger context (e.g., `generated/models`), it could still map to `@example/core`, but no further evidence rules out this interpretation.
