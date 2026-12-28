

**Decision Policy**  
If the path starts with `sdk/tests/` (condition **b**), assign `@example/quality`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**), assign `@example/payments`. If any directory component is `generated` (condition **c**), assign `@example/sdk-tooling`. If none of the above apply, default to `@example/core`.  

**Conditions and Labels**  
- **Condition 1 (b):** `sdk/tests/` prefix → `@example/quality`.  
- **Condition 2 (a):** `payments` directory under `sdk/src/` or `sdk/tests/` → `@example/payments`.  
- **Condition 3 (c):** `generated` directory component → `@example/sdk-tooling`.  
- **Default:** All other cases → `@example/core`.  

**Key Rationale**  
- **Condition 2 (a)** prioritizes `payments` contexts (e.g., `sdk/tests/payments/`) over `sdk/tests/` (condition **b**), aligning with feedback that `sdk/tests/payments/` should map to `@example/payments`.  
- **Condition 3 (c)** captures `generated` directories (e.g., `sdk/src/payments/v1/generated/`) as `@example/sdk-tooling`, resolving conflicts with earlier rules.  
- **Default** ensures consistency for paths like `sdk/tests/payments/v2/generated/models/test_refund.py` (which satisfies **a** and **c** but is labeled `@example/core` in feedback).  

**Uncertainty**  
- The interaction between **a** and **c** (e.g., `sdk/tests/payments/v2/generated/models/test_refund.py`) is ambiguous. While **a** takes precedence, the feedback indicates `@example/core` is correct, suggesting **a** and **c** may not always override each other. This conflict is resolved by the default label in the policy.  

**Final Rule**  
- **If** the path starts with `sdk/tests/` → `@example/quality`.  
- **Else if** the directory after `sdk/src/` or `sdk/tests/` is `payments` → `@example/payments`.  
- **Else if** any directory component is `generated` → `@example/sdk-tooling`.  
- **Else** → `@example/core`.