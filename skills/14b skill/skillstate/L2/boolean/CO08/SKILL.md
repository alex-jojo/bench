

**Decision Policy:**

1. **If the path contains `generated` (c), `models` (e), and ends with `.py` (f), assign to `@example/core`.**  
   *(Condition: c AND e AND f)*  

2. **If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (a), assign to `@example/payments`.**  
   *(Condition: a)*  

3. **If the path starts with `sdk/tests/` (b) and contains `v2` (d), assign to `@example/sdk-tooling`.**  
   *(Condition: b AND d)*  

4. **Default to `@example/quality`.**  

---

**Rationale:**  
- **Condition 1** prioritizes files in `generated/models` directories with `.py` extensions for `@example/core`, resolving conflicts like `sdk/tests/payments/v2/generated/models/test_refund.py` (CO08-004).  
- **Condition 2** ensures explicit `payments` directories (`sdk/src/payments/` or `sdk/tests/payments/`) are labeled `@example/payments`, aligning with CO08-001 and CO08-005.  
- **Condition 3** targets `sdk/tests/` paths with `v2` (e.g., `sdk/tests/orders/v2/...`) for `@example/sdk-tooling`, avoiding overgeneralization.  
- **Default** (`@example/quality`) captures unclassified cases, including paths with `models` or `generated` in non-`payments` directories (e.g., `sdk/src/orders/v2/models/...`).  

**Uncertainties:**  
- **Overlap in `payments` + `models`/`generated`:** Files like `sdk/src/payments/v1/models/refund.py` (CO08-006) are labeled `@example/quality` despite satisfying `a` and `e`. This suggests `models` in `payments` might override `a`, but the rule above does not explicitly address this. Further validation is needed.  
- **`v2` vs. `models`:** Condition 3 uses `v2` (d) alone, but `models` (e) in `sdk/tests/` may also warrant `@example/sdk-tooling` (as in CO08-001). The current rule may underassign in such cases.  

**Fact Usage:**  
- **a, b, c, d, e, f** are each used exactly once across conditions.  
- **Labels:** `@example/core`, `@example/payments`, `@example/sdk-tooling`, and `@example/quality` are assigned once each.