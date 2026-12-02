---
name: CO-co07-h15
description: |
  The file path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`), which maps to the team `@example/payments`. The submitted label `@example/quality` is incorrect because the path explicitly matches condition a, which takes precedence over other conditions.
---

The file path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`), which maps to the team `@example/payments`. The submitted label `@example/quality` is incorrect because the path explicitly matches condition a, which takes precedence over other conditions. 

**Skill:**  
If the path starts with `sdk/tests/payments/` (regardless of deeper directories), the team is `@example/payments`. This overrides other conditions like `b` (path starts with `sdk/tests/`) or `c/d/e` (presence of `generated`, `v2`, or `models`). The filename ending in `.py` (condition f) is irrelevant here.  

**Unresolved alternative:**  
If the path were `sdk/tests/payments/models/file.py`, it would satisfy both `a` and `e`, but the rules prioritize `a` first. However, this case does not involve such ambiguity.  

**Instance-specific guidance:**  
Always check if the path contains `sdk/tests/payments/` as the immediate child of `sdk/tests/` first. If true, the team is `@example/payments`.
