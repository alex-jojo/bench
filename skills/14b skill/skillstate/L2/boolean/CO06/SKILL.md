

**Decision Policy:**  
1. **@example/sdk-tooling** if any directory component is `generated`, `v2`, or `models` **and** the filename ends with `.py` (c OR d OR e AND f).  
2. **@example/payments** if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a).  
3. **@example/quality** if the path starts with `sdk/tests/` **and** does not contain `generated`, `v2`, or `models` (b AND NOT (c OR d OR e)).  
Default to **@example/core** if none apply.  

---

**Rationale:**  
- **Condition 1** prioritizes `@example/sdk-tooling` for non-test paths with `generated`, `v2`, or `models` **and** `.py` files (e.g., CO06-005’s `sdk/tests/payments/v1/generated/...` is excluded due to `.test.ts`, but `sdk/src/payments/v2/models/refund.py` would trigger this).  
- **Condition 2** assigns `@example/payments` strictly to paths where `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/` (e.g., CO06-006’s `sdk/src/payments/v1/...`).  
- **Condition 3** assigns `@example/quality` to test-only paths without `generated`, `v2`, or `models` (e.g., CO06-001’s `sdk/tests/orders/v2/generated/...` is excluded due to `generated`, but `sdk/tests/non-payments/test_file.py` would trigger this).  
- **Default** (`@example/core`) applies to all other cases (e.g., paths with `generated` but not `.py`, or ambiguous test paths).  

**Uncertainties:**  
- **CO06-005** and **CO06-001** show conflicting outcomes for paths with `generated` in `sdk/tests/payments/`. The policy assumes `@example/core` takes precedence over `@example/payments` when `generated`, `v2`, or `models` are present, but this may not align with all edge cases.  
- **CO06-007**’s correct label (`@example/quality`) for a path with `models` under `sdk/src/payments/` contradicts the policy unless additional exceptions are introduced (e.g., `models` in `sdk/src/payments/` overrides `@example/payments`).  

This policy adheres to the public facts and prioritizes explicit conditions over defaults, while acknowledging unresolved conflicts in test paths with `generated`, `v2`, or `models`.