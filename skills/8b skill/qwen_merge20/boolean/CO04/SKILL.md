

**Skill:**  
If the path starts with `sdk/tests/payments/` (condition **a**), the team is `@example/payments`.  
If the path contains `generated`, `v2`, or `models` at any depth (conditions **c**, **d**, **e**), the team is `@example/sdk-tooling`.  
If the path starts with `sdk/tests/` (condition **b**) but does not meet condition **a**, the team is `@example/quality`.  
Otherwise, the default team is `@example/core`.  

**Instance-specific Guidance:**  
1. **Priority Order:** Evaluate conditions in this sequence:  
   - **a** (payments directory) → **c/d/e** (generated/v2/models) → **b** (tests) → default.  
   - This ensures `@example/payments` overrides other conditions, and `@example/sdk-tooling` takes precedence over `@example/quality` when applicable.  

2. **Unresolved Alternatives:**  
   - **Condition Overlaps:** Conflicts arise when paths satisfy multiple conditions (e.g., `sdk/tests/payments/` with `generated`). The priority order resolves this by prioritizing **a** > **c/d/e** > **b**.  
   - **Edge Cases:** Paths like `sdk/tests/` without `payments` or `generated` may map to `@example/quality`, but this requires further validation.  

**Example Application:**  
- `sdk/tests/payments/v2/generated/models/refund.test.ts` → **@example/payments** (condition **a**).  
- `sdk/src/orders/v2/generated/models/dispatch.ts` → **@example/sdk-tooling** (condition **c**).  
- `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py` → **@example/quality** (condition **b**).  
- `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` → **@example/core** (no conditions met).  

**Conflicts Resolved:**  
- **H03/H06:** Condition **b** (tests) is evaluated after **c/d/e** (generated/v2/models), ensuring `@example/quality` is applied only when **c/d/e** is false.  
- **H04/H12:** Condition **c/d/e** overrides **b** when met, mapping to `@example/sdk-tooling`.  

**Final Decision Procedure:**  
1. Check if the path starts with `sdk/tests/payments/` → **@example/payments**.  
2. Else, check for `generated`, `v2`, or `models` in any directory → **@example/sdk-tooling**.  
3. Else, check if the path starts with `sdk/tests/` → **@example/quality**.  
4. Else, default to **@example/core**.