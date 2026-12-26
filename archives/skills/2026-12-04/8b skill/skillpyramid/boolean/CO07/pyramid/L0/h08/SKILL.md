---
name: CO-co07-h08
description: |
  Based on the observation that the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` was correctly labeled as `@example/payments`, we infer the following:
---

Based on the observation that the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` was correctly labeled as `@example/payments`, we infer the following:

**Skill:**  
When the path starts with `sdk/tests/` (condition **b**), the team is `@example/payments`. This is supported by the example where condition **b** was met, and the correct label was `@example/payments`. While this contradicts typical expectations (tests usually belong to quality), the example explicitly confirms this mapping. Other possibilities (e.g., tests belonging to quality) are ruled out by the feedback for this observation.  

**Unresolved Alternative:**  
The team ownership for `sdk/tests/` paths could depend on deeper directory structures (e.g., `orders` or `v2`) not analyzed here. However, the current evidence confirms that `@example/payments` is the correct label for this specific case.  

**Guidance:**  
For paths starting with `sdk/tests/`, prioritize `@example/payments` unless additional context (e.g., nested directories like `generated`, `v2`, or `models`) suggests otherwise. Further examples are needed to validate this rule broadly.
