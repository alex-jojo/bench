---
name: CO-co11-h16
description: |
  The observation indicates that the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` was incorrectly labeled as `@example/sdk-tooling`. The correct team is `@example/quality` because the path starts with `sdk/tests/` (condition **b**), which maps to `@example/quality`.
---

The observation indicates that the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` was incorrectly labeled as `@example/sdk-tooling`. The correct team is `@example/quality` because the path starts with `sdk/tests/` (condition **b**), which maps to `@example/quality`. 

**Skill:**  
Paths starting with `sdk/tests/` (condition **b**) are always assigned to `@example/quality`, regardless of other directories (e.g., `generated`, `v2`). This overrides conditions **c**, **d**, or **e**. The user's submission mistakenly applied condition **c** (generated directory) instead of **b**. 

**Unresolved Alternative:**  
While `generated` directories (condition **c**) typically map to `@example/sdk-tooling`, this example confirms that **b** takes precedence. Future cases must prioritize **b** over other conditions when applicable.
