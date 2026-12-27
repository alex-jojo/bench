

The correct team for a file path is determined by evaluating the conditions in the following order: **a (payments under sdk/src/ or sdk/tests/)**, **c (generated)**, **d (v2)**, **e (models)**, and finally the default (`@example/core`). 

### Key Rules:
1. **Condition a** takes precedence if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`. This maps to `@example/payments`.
2. **Condition c** (directory contains `generated`) maps to `@example/sdk-tooling`.
3. **Condition d** (directory contains `v2`) maps to `@example/core`.
4. **Condition e** (directory contains `models`) maps to `@example/sdk-tooling`.
5. If none of the above apply, the default is `@example/core`.

### Example Analysis:
- **Path**: `sdk/src/orders/v2/custom/models/dispatch.ts`  
  - Contains `v2` → **Condition d** → `@example/core`.
- **Path**: `sdk/src/orders/v1/custom/models/dispatch.ts`  
  - Contains `models` → **Condition e** → `@example/sdk-tooling`.
- **Path**: `sdk/src/payments/v1/custom/codecs/refund_codec.ts`  
  - Contains `payments` under `sdk/src/` → **Condition a** → `@example/payments`.

### Unresolved Conflicts:
- **H03** shows a contradiction where `payments` under `sdk/src/` is mapped to `@example/payments`, but the user submitted `@example/quality` and received correct feedback. This suggests possible rule ambiguity or exceptions not explicitly defined.
- **H20** indicates that `generated` in the path may override `payments`, but this is not clearly defined in the rules.

### Final Skill:
If the path contains `payments` under `sdk/src/` or `sdk/tests/`, the team is `@example/payments`. If `generated` is present, the team is `@example/sdk-tooling`. If `v2` is present, the team is `@example/core`. If `models` is present, the team is `@example/sdk-tooling`. If none of these conditions apply, the default is `@example/core`. 

**Answer:** `@example/core` (if none of the conditions are met).