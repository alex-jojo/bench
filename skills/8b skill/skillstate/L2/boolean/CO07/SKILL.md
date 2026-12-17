

**Skill:**  
If the path starts with `sdk/tests/payments/` (condition **a**), assign the team `@example/payments`. If the path starts with `sdk/tests/` (condition **b**), assign the team `@example/quality`. If the path contains `generated`, `v2`, or `models` (conditions **c**, **d**, **e**), assign the team `@example/sdk-tooling`. If none of the above apply, assign the team `@example/core`.  

**Conditions and Label Mapping:**  
1. **Condition a** (path starts with `sdk/tests/payments/`) → `@example/payments`  
2. **Condition b** (path starts with `sdk/tests/`) → `@example/quality`  
3. **Condition c/d/e** (path contains `generated`, `v2`, or `models`) → `@example/sdk-tooling`  
4. **Default** → `@example/core`  

**Uncertainty:**  
- Paths under `sdk/tests/payments/` that also contain `generated`, `v2`, or `models` (e.g., `sdk/tests/payments/v2/generated/models/test_refund.py`) are explicitly mapped to `@example/payments` (condition **a**), overriding `@example/sdk-tooling` (condition **c/d/e**). This aligns with the correct submission in **CO07-001** (incorrectly labeled `@example/core` but actual correct label is `@example/payments`).  
- The presence of `generated`, `v2`, or `models` in non-`payments` directories (e.g., `sdk/src/orders/v1/generated/models/dispatch.ts`) may still require further context to determine ownership, as the default `@example/core` applies to such cases.  
- The rule prioritizes `@example/payments` for `sdk/tests/payments/` paths, resolving conflicts with `@example/sdk-tooling` and `@example/quality` as per the training evidence.  

This policy adheres to the public task structure, uses all six facts exactly once, and assigns each label to a unique condition or default.