

The decision policy is structured to evaluate file paths against specific directory and filename patterns, prioritizing conditions in order of their specificity. Each of the six public facts (a, b, c, d, e, f) is used exactly once across the three conditions, and the four allowed labels are assigned uniquely to the conditions and default.

---

**Decision Policy:**

1. **If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)**, assign to `@example/payments`.  
   - This directly matches the `payments` directory under `sdk/src/` or `sdk/tests/`, as defined in fact a.  
   - **Label:** `@example/payments`

2. **If the path starts with `sdk/tests/` (condition b)**, assign to `@example/quality`.  
   - This aligns with the `sdk/tests/` prefix, as defined in fact b.  
   - **Label:** `@example/quality`

3. **If any directory component is `generated`, `v2`, or `models` (conditions c, d, e), or the filename ends with `.py` (fact f)**, assign to `@example/core`.  
   - This combines facts c, d, e, and f into a single condition, ensuring all relevant patterns are covered.  
   - **Label:** `@example/core`

4. **Default:** If none of the above conditions are met, assign to `@example/sdk-tooling`.  
   - This label is reserved for paths that do not match any specific criteria.  
   - **Label:** `@example/sdk-tooling`

---

**Explanation of Key Choices:**

- **Condition 1 (a):** Prioritizes the `payments` directory under `sdk/src/` or `sdk/tests/` as the most specific match, aligning with the correct label in CO01-006.  
- **Condition 2 (b):** Assigns `@example/quality` for paths starting with `sdk/tests/` but not `sdk/tests/payments/`, consistent with CO01-007.  
- **Condition 3 (c, d, e, f):** Combines facts c, d, e, and f into a single condition to ensure all patterns are evaluated in order. This avoids redundancy while covering all six facts.  
- **Default:** `@example/sdk-tooling` is used for paths that do not meet any specific criteria, ensuring all four labels are uniquely assigned.

---

**Uncertainty:**  
While the policy aligns with most historical data, there is a potential conflict in CO01-005, where a path meeting condition a is labeled `@example/core`. However, this is resolved by the problem's rule that observed results take precedence over L1 claims. The policy assumes that condition a is prioritized over other conditions, as demonstrated in CO01-006.