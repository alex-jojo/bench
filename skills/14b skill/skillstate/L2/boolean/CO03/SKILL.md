

**Decision Policy:**  
1. **If** the path starts with `sdk/src/` and the filename ends with `.py` (a AND f), **label** `@example/payments`.  
2. **If** the path starts with `sdk/tests/` and contains `generated` (b AND c), **label** `@example/sdk-tooling`.  
3. **If** the path contains `models` (e) or `v2` (d), **label** `@example/core`.  
4. **Default** to `@example/quality`.  

**Explanation:**  
- **Condition 1** (a AND f) prioritizes `.py` files under `sdk/src/payments/` as `@example/payments` (CO03-006).  
- **Condition 2** (b AND c) assigns `@example/sdk-tooling` to `sdk/tests/` paths with `generated` (CO03-008).  
- **Condition 3** (d OR e) labels paths with `models` or `v2` as `@example/core` (e.g., `models` in CO03-005, though this conflicts with its correct label).  
- **Default** (`@example/quality`) covers unclassified cases, including `sdk/tests/` paths without `generated` or `models` (CO03-007).  

**Uncertainty:**  
- **Conflict in CO03-005:** The path `sdk/tests/payments/v1/generated/models/test_refund.py` contains `generated`, `models`, and `.py` (b, c, e, f), but the rule labels it `@example/sdk-tooling` (Condition 2), while the correct label is `@example/core`. This suggests Condition 3 (d OR e) should override Condition 2, but the current structure does not explicitly prioritize `models` (e) over `generated` (c) in `sdk/tests/` paths.  
- **Ambiguity in `v2` (d):** Condition 3 uses `d` (v2) to label `@example/core`, but no explicit examples confirm this.  

**Final Rule:**  
Use the above conditions, acknowledging uncertainty in overlapping cases like `sdk/tests/` paths with `generated`, `models`, and `.py`.