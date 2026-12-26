---
name: CO-co07-h02
description: |
  The correct team for the file path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` is determined by condition **b** (the path starts with `sdk/tests/`), which maps to the label `@example/quality`.
---

The correct team for the file path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` is determined by condition **b** (the path starts with `sdk/tests/`), which maps to the label `@example/quality`. 

**Skill Induction:**  
The path starting with `sdk/tests/` directly satisfies condition **b**, leading to the team `@example/quality`. This is confirmed by the correct feedback for the submission. The conditions are evaluated in order, and **b** is the first true condition here. 

**Unresolved Alternatives:**  
- If the path were in `sdk/src/payments/`, condition **a** would apply, mapping to `@example/payments`.  
- If the path contained `generated/`, `v2/`, or `models/` directories, condition **c/d/e** would override **b**.  
- The filename ending in `.py` (condition **f**) only applies if none of the other conditions are met, defaulting to `@example/core`.  

**Instance-Specific Guidance:**  
Always prioritize condition **b** when the path starts with `sdk/tests/`, as it is the first true condition in this case.
