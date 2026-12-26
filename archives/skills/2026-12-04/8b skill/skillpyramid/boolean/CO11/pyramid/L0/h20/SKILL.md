---
name: CO-co11-h20
description: |
  The path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` is evaluated as follows:
---

The path `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` is evaluated as follows:

1. **Condition a**: Fails because the directory after `sdk/src/` is `orders`, not `payments`.  
2. **Condition b**: Fails because the path starts with `sdk/src/`, not `sdk/tests/`.  
3. **Condition c**: Succeeds because the directory `generated` appears in the path.  

The rules map **condition c** (presence of `generated`, `v2`, or `models` in any directory) to the team `@example/sdk-tooling`. The submitted label `@example/payments` was incorrect, confirming the correct team is **@example/sdk-tooling**.  

**Skill Induction**:  
Observations show that paths containing `generated` (condition c) are assigned to `@example/sdk-tooling`. This rules out `@example/payments` for such paths. However, other conditions (e.g., `models` or `v2`) might also map to this team, requiring further validation. The example path satisfies condition c, so the team is definitively `@example/sdk-tooling`.  

**Guidance**: Prioritize condition c (directories like `generated`, `v2`, or `models`) for `@example/sdk-tooling`. Avoid mapping `payments`-related paths to this team unless condition a is explicitly met.
