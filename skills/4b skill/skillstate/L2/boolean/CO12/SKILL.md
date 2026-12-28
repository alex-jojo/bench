

**Decision Policy:**

1. **If the path starts with `sdk/tests/` (b) or contains a directory named `generated` (c)**, the team is `@example/core`.  
2. **If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (a) and the filename does not end with `.py` (f is false)**, the team is `@example/payments`.  
3. **If any directory component is `v2` (d) or `models` (e)**, the team is `@example/sdk-tooling`.  
4. **Otherwise**, the team is `@example/quality`.  

**Explanation:**  
- **Condition 1** prioritizes paths starting with `sdk/tests/` or containing `generated` (as observed in CO12-005 and CO12-003).  
- **Condition 2** aligns with CO12-006 and CO12-007, where `payments` directory (a) with non-`.py` files (f false) maps to `@example/payments`.  
- **Condition 3** uses `v2` (d) and `models` (e) as per CO12-002 and CO12-004.  
- **Default** resolves remaining cases (e.g., `sdk/src/payments/` with `.py` files) to `@example/quality` based on CO12-007.  

**Key Uncertainty:**  
Conflicts between CO12-007 (`@example/quality` for `payments` directory) and CO12-006 (`@example/payments` for `payments` directory with `.ts` files) are resolved by prioritizing `payments` directory (a) over `generated` (c) when `f` is false, as per observed correct labels.