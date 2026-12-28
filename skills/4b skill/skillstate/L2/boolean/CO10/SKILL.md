

The decision policy is structured to prioritize conditions based on the presence of specific directory components and filename patterns, ensuring each of the six public facts (a, b, c, d, e, f) is used exactly once across three conditions. The four allowed labels are assigned uniquely to the conditions and default, aligning with observed correctness in historical submissions.

**Decision Policy:**  
1. **If the path starts with `sdk/tests/` (b)** → `@example/quality`.  
2. **If the path has `payments` immediately after `sdk/src/` (a) **and** the filename ends with `.py` (f)** → `@example/sdk-tooling`.  
3. **If the path contains `generated` (c), `v2` (d), or `models` (e)** → `@example/core`.  
4. **Default** → `@example/payments`.  

**Explanation:**  
- **Condition 1** (b) prioritizes `sdk/tests/` paths, ensuring test files are labeled as `quality` as observed in CO10-007.  
- **Condition 2** (a and f) matches paths like `sdk/src/payments/v2/custom/models/refund.py`, where `payments` under `sdk/src/` and `.py` filename align with `sdk-tooling` (CO10-008).  
- **Condition 3** (c, d, e) addresses paths with `generated`, `v2`, or `models` in any directory, mapping to `core` (CO10-005).  
- The **default** (`payments`) applies only when none of the above conditions are met, ensuring consistency with cases like `sdk/src/payments/v1/custom/codecs/refund_codec.ts` (CO10-006).  

This policy resolves conflicts by prioritizing `sdk/tests/` over `payments` under `sdk/src/`, and ensures all six facts are used once.