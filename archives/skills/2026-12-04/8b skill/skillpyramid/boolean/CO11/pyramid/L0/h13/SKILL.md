---
name: CO-co11-h13
description: |
  The path `sdk/tests/orders/v2/custom/models/test_dispatch.py` starts with `sdk/tests/` (condition **b** is true). However, the submitted label `@example/quality` was marked incorrect. This implies the correct team is not associated with condition **b**.
---

The path `sdk/tests/orders/v2/custom/models/test_dispatch.py` starts with `sdk/tests/` (condition **b** is true). However, the submitted label `@example/quality` was marked incorrect. This implies the correct team is not associated with condition **b**. 

**Skill Induction:**  
The example demonstrates that condition **b** (path starts with `sdk/tests/`) does not map to `@example/quality`. The presence of `v2` and `models` in the directory structure (conditions **d** and **e**) suggests the file might relate to core SDK infrastructure. However, the first true condition (**b**) overrides lower-priority rules. The feedback rules out `@example/quality`, leaving `@example/sdk-tooling` or `@example/core` as possible correct teams. Without explicit mapping, the correct team remains ambiguous, but the example invalidates the assumption that `@example/quality` is the default for test files. 

**Guidance:**  
- Condition **b** (tests) may map to `@example/sdk-tooling` or `@example/core`, not `@example/quality`.  
- The presence of `v2`/`models` (conditions **d**/**e**) might indicate `@example/core`, but this depends on condition priority.  
- The example rules out `@example/quality` for test files, suggesting alternative team ownership.  

**Unresolved Alternative:**  
The correct team could be `@example/sdk-tooling` (tooling for tests) or `@example/core` (core SDK infrastructure). Further observations are needed to confirm.
