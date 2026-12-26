

# Team Ownership Decision Procedure

## Skill
If a path begins with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), the team is always **@example/payments**, overriding any other conditions.  
If the path starts with `sdk/tests/` (condition **b**), the team is **@example/quality**.  
If any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, **e**), the team is **@example/sdk-tooling**.  
If none of the above apply, the default team is **@example/core**.  

## Guidance
1. **Prioritize condition a** for paths in `sdk/src/payments/` or `sdk/tests/payments/`.  
2. **Condition b (sdk/tests/)** maps to **@example/quality**, but **condition c/d/e (generated/v2/models)** override it if present.  
3. **Condition c/d/e** takes precedence over **condition b** in nested paths (e.g., `sdk/tests/orders/v2/generated/models/`).  
4. **Default to @example/core** only when no conditions apply.  

## Unresolved Alternatives
- **Conflicting mappings**: Some sources suggest `sdk/tests/` paths might map to `@example/core` (e.g., H05), but most evidence aligns with `@example/quality`.  
- **Nested directories**: Ambiguity remains about whether `generated/v2/models` in `sdk/tests/` paths override condition **b**.  
- **Edge cases**: Paths like `sdk/tests/payments/v2/` require explicit validation to confirm condition **a** overrides **b**.  

## Example Application
- `sdk/src/payments/v2/custom/models/dispatch.ts` → **@example/payments** (condition a)  
- `sdk/tests/orders/v2/generated/models/test_dispatch.py` → **@example/sdk-tooling** (condition c/d/e)  
- `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` → **@example/payments** (condition a)  
- `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` → **@example/core** (default)