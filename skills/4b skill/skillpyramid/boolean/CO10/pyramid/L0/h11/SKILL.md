---
name: CO-co10-h11
description: |
  The file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` is evaluated against the conditions as follows:
---

The file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` is evaluated against the conditions as follows:

1. **Condition a** (directory after `sdk/src/` is `payments`): Fails because the directory is `orders`.  
2. **Condition b** (path starts with `sdk/tests/`): Fails because the path is `sdk/src/`.  
3. **Condition c** (directory component is `generated`): Satisfied (the path includes `generated`).  

Since **condition c** is true, the team is determined by the `generated` directory. Based on the rules, this maps to the team `@example/sdk-tooling`. The submitted label `@example/payments` was incorrect, confirming that the correct team is not `@example/payments`.  

**Skill**:  
If a directory component is `generated`, the team is `@example/sdk-tooling`. If `v2` is present, it does not override `generated` in this context. The filename ending in `.ts` (not `.py`) does not affect the team.  

**Unresolved Alternative**:  
The presence of `v2` (condition d) could theoretically influence the team, but since `generated` (condition c) is checked first, it takes precedence. The default (if none of the conditions apply) would map to `@example/core` or `@example/quality`, but this case is resolved by condition c.  

**Answer**: `@example/sdk-tooling`
