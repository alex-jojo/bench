---
name: CO-co07-h06
description: |
  The correct team for the file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` is determined by the following logic:
---

The correct team for the file path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` is determined by the following logic:

1. **Condition b** is true because the path starts with `sdk/tests/`. According to the rules, this directly maps to the team `@example/quality`.  
2. The submitted label `@example/payments` is incorrect because it fails to account for the `sdk/tests/` prefix, which overrides the earlier conditions.  
3. Other conditions (e.g., `generated`, `v2`, or `models` directories) are not relevant here since the path already satisfies condition b.  

**Skill:**  
The team is determined by the first true condition in the order of `a`, `b`, and `(c/d/e)`. If the path starts with `sdk/tests/`, the team is always `@example/quality`, regardless of other directory components.  

**Unresolved Alternative:**  
If the path were `sdk/tests/models/...`, condition e (`models`) would take precedence over `b`, but in this case, `b` is sufficient.  

**Answer:** `@example/quality`
