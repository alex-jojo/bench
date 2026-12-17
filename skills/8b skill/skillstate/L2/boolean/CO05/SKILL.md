

**Decision Policy:**  
1. **If the path starts with `sdk/tests/payments/` or `sdk/src/payments/` (a), assign `@example/payments`.**  
2. **If the path starts with `sdk/tests/` (b), assign `@example/quality`.**  
3. **If any directory component is `generated`, `v2`, or `models` (c/d/e) **and** the filename ends with `.py` (f), assign `@example/sdk-tooling`.**  
**Default:** If none of the above, assign `@example/core`.  

**Rationale:**  
- **Condition 1 (a):** Prioritizes `payments` directories directly after `sdk/src/` or `sdk/tests/`, aligning with correct labels for paths like `sdk/tests/payments/v2/generated/models/...` (CO05-008).  
- **Condition 2 (b):** Assigns `@example/quality` to `sdk/tests/` paths not covered by `a`, resolving cases like `sdk/tests/orders/...` (CO05-007).  
- **Condition 3 (c/d/e + f):** Combines `generated`, `v2`, or `models` with `.py` files (e.g., `sdk/tests/payments/v2/generated/models/refund.py`) to flag tooling files, avoiding misclassification (CO05-002).  
- **Default:** Catches remaining paths (e.g., `sdk/src/orders/v1/custom/models/...` in CO05-005) where no explicit rules apply.  

**Uncertainty:**  
- Paths with `generated`, `v2`, or `models` outside `payments/` (e.g., `sdk/src/orders/v2/generated/...`) may require further refinement.  
- Filename extensions (f) are explicitly tied to `@example/sdk-tooling`, but non-.py files under `generated`/`models` might need additional checks.