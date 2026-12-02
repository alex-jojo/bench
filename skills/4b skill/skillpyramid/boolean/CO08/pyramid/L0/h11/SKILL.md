---
name: CO-co08-h11
description: |
  The correct team for the path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` is determined by the condition **b**, which states that the path starts with `sdk/tests/`. This satisfies the second condition in the ordered evaluation, leading to the team `@example/payments`.
---

The correct team for the path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` is determined by the condition **b**, which states that the path starts with `sdk/tests/`. This satisfies the second condition in the ordered evaluation, leading to the team `@example/payments`. 

**Skill Induction:**  
The observations establish that paths starting with `sdk/tests/` (condition **b**) map to `@example/payments`, while paths with `generated` (condition **c**) or `v2` (condition **d**) may map to other teams. However, the evidence rules out alternatives like `@example/quality` or `@example/core` in this case. The team for `sdk/tests/` is confirmed as `@example/payments` based on the example's correct feedback. 

**Instance-Specific Guidance:**  
- **Condition b** (path starts with `sdk/tests/`) directly maps to `@example/payments` in this case.  
- **Condition c** (presence of `generated`) is not the determining factor here, as the path satisfies **b** first.  
- **Unresolved Alternative:** If a path satisfies both **b** and **c**, further rules would need to resolve the priority, but this case only involves **b**.  

**Final Skill:**  
If a path starts with `sdk/tests/`, the team is `@example/payments`. Otherwise, check for `generated`, `v2`, or `models` directories, or default to `@example/core`.
