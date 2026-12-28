---
name: CO-co10-h09
description: |
  The correct team for the file path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` is determined by the following reasoning:
---

The correct team for the file path `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` is determined by the following reasoning:

1. **Condition b** is true because the path starts with `sdk/tests/`. According to the rules, this directly maps to the team `@example/quality`.  
2. The submitted label `@example/sdk-tooling` was incorrect, confirming that the correct team is `@example/quality`.

**Skill**:  
If the file path starts with `sdk/tests/`, the team is `@example/quality`. This is the first true condition in the evaluation order.  

**Unresolved Alternative**:  
If the path contains `generated` or `v2` directories, further conditions might apply, but in this case, condition b overrides them.  

**Instance-Specific Guidance**:  
Always check condition b first (path starts with `sdk/tests/`) as it is the highest priority.
