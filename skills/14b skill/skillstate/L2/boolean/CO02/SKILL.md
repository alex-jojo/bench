

**Decision Policy:**  
1. **If** the path starts with `sdk/src/payments/` or `sdk/tests/payments/` **and** contains a directory named `models` **and** the filename ends with `.py` (conditions **a**, **e**, **f**), assign to **`@example/core`**.  
2. **If** the path starts with `sdk/tests/` **and** contains a directory named `generated` (conditions **b**, **c**), assign to **`@example/quality`**.  
3. **If** the path contains a directory named `v2` (condition **d**), assign to **`@example/sdk-tooling`**.  
4. **Default** to **`@example/payments`** for all other cases.  

**Rationale:**  
- **Condition 1** addresses the explicit case where `.py` files in `payments` directories with `models` are labeled `@example/core` (e.g., CO02-004).  
- **Condition 2** aligns with paths in `sdk/tests/` with `generated` being labeled `@example/quality` (e.g., CO02-006).  
- **Condition 3** assigns `@example/sdk-tooling` for `v2` directories, which often appear in tooling contexts.  
- **Default** to `@example/payments` for paths in `payments` directories not meeting earlier conditions (e.g., CO02-005’s `sdk/src/payments/v2/custom/codecs/refund_codec.ts`).  

**Uncertainty:**  
- Paths in `payments` with `v2` or `generated` may conflict with this rule (e.g., CO02-001’s `sdk/src/payments/v2/generated/models/refund.py` was labeled `@example/core` but submitted as `@example/core` with `correct: false`). This suggests the rule may misclassify such cases.  
- Non-`.py` files in `payments` with `models` (e.g., `sdk/src/payments/v2/models/refund.ts`) default to `@example/payments`, but their correct labels are unverified.