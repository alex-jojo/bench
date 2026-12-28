

**Decision Policy:**

1. **If the path starts with `sdk/tests/` (b) and the filename ends with `.py` (f)** → `@example/core`  
2. **If the path contains a directory named `generated` (c) or `v2` (d)** → `@example/payments`  
3. **If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (a) and the directory contains `models` (e)** → `@example/quality`  
4. **Default** → `@example/sdk-tooling`  

---

**Explanation:**  
- **Condition 1** prioritizes `.py` files under `sdk/tests/` (e.g., `sdk/tests/payments/v2/generated/models/test_refund.py`) as `@example/core`, aligning with bucket CO07-005.  
- **Condition 2** overrides `sdk/tests/` paths with `generated`/`v2` directories (e.g., `sdk/tests/orders/v1/custom/models/test_dispatch.py`) to `@example/payments`, as seen in bucket CO07-006.  
- **Condition 3** ensures `models` under `payments` directories (e.g., `sdk/tests/payments/v2/custom/models/refund.test.ts`) are labeled `@example/quality`, resolving conflicts in bucket CO07-001.  
- **Default** handles unclassified paths, such as `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`, as `@example/sdk-tooling`.  

**Conflicts Resolved:**  
- Bucket CO07-004 (`sdk/tests/payments/v1/generated/models/test_refund.py`) is classified under `@example/core` via **Condition 2** (generated), overriding `payments` (a).  
- Bucket CO07-005 (`sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`) is classified under `@example/core` via **Condition 1** (`.py`), resolving ambiguity.  

**Uncertainty:**  
- Paths with `models` (e) and `payments` (a) may conflict (e.g., `sdk/tests/payments/v2/models/refund.py`), but **Condition 3** explicitly assigns `@example/quality` to such cases, ensuring consistency.