---
name: CO-co05-h13
description: |
  The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/`, satisfying **condition b**. According to the rules, this would map to the team **@example/quality**. The submitted label `@example/core` was incorrect, confirming that **condition b** overrides the default.
---

The path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` starts with `sdk/tests/`, satisfying **condition b**. According to the rules, this would map to the team **@example/quality**. The submitted label `@example/core` was incorrect, confirming that **condition b** overrides the default. 

**Skill:**  
When a path starts with `sdk/tests/`, the team is **@example/quality** (condition b). This is supported by the feedback ruling out `@example/core` for this path. However, the mapping between other conditions (e.g., a, c/d/e) to labels remains untested in this trajectory. 

**Instance Guidance:**  
- **Condition b** (path starts with `sdk/tests/`) → **@example/quality**.  
- **Condition a** (payments directory) and **c/d/e** (generated/v2/models) are unresolved in this case.  
- **Default** (no conditions met) → **@example/core**.
