

The decision policy must evaluate three conditions in order, using each of the six public facts (a, b, c, d, e, f) exactly once across the conditions. The labels must be assigned to each condition and the default, ensuring all four allowed labels are used once. The conditions are structured to prioritize paths starting with `sdk/tests/`, followed by `sdk/src/payments/`, and then directories containing `generated`, `v2`, or `models`. The default assigns `@example/core` when no condition is met. 

**Decision Policy:**  
1. **If the path starts with `sdk/tests/` (b) AND contains a `v2` directory (d)** → `@example/quality`.  
2. **If any directory component is `generated` (c) AND is also `models` (e)** → `@example/sdk-tooling`.  
3. **If the directory immediately after `sdk/src/` is `payments` (a) AND the filename ends with `.py` (f)** → `@example/payments`.  
4. **Default** → `@example/core`.  

**Explanation:**  
- **Condition 1** prioritizes `sdk/tests/` paths with `v2`, aligning with `@example/quality` (e.g., `sdk/tests/orders/v2/...`).  
- **Condition 2** targets `generated/models` directories, assigning `@example/sdk-tooling` (e.g., `sdk/src/orders/v1/generated/models/...`).  
- **Condition 3** identifies `sdk/src/payments/` with `.py` files, labeling them `@example/payments` (e.g., `sdk/src/payments/v1/custom/codecs/refund_codec.py`).  
- **Default** ensures `@example/core` for all other cases, resolving conflicts when multiple conditions are irrelevant.  

This structure adheres to the public facts and labels, ensuring all six facts are used once and all four labels are assigned uniquely.