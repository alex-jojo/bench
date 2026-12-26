

**Decision Policy:**  
- **Condition 1:** If **a AND f** (path starts with `sdk/src/payments/` or `sdk/tests/payments/` **and** filename ends with `.py`) → label **@example/sdk-tooling**.  
- **Condition 2:** If **(c OR d OR e) AND f** (path contains `generated`, `v2`, or `models` **and** filename ends with `.py`) → label **@example/core**.  
- **Condition 3:** If **b** (path starts with `sdk/tests/`) → label **@example/quality**.  
- **Default:** If none of the above apply → label **@example/payments**.  

**Rationale:**  
1. **Condition 1** prioritizes Python files (`f`) in `payments` directories (`a`), aligning with examples where `.py` files under `payments` are labeled **@example/sdk-tooling** (e.g., CO10-008).  
2. **Condition 2** captures non-`payments` files with `generated`, `v2`, or `models` and `.py` extensions, assigning them to **@example/core** (e.g., CO10-004).  
3. **Condition 3** assigns **@example/quality** to test files (`b`) not under `payments` (e.g., CO10-007).  
4. **Default** assigns **@example/payments** to all other cases, ensuring all four labels are used exactly once.  

**Validation Against Training Data:**  
- **CO10-001:** `a AND f` → **@example/sdk-tooling** (correct).  
- **CO10-004:** `(c OR d OR e) AND f` → **@example/core** (correct).  
- **CO10-007:** `b` (not `a`) → **@example/quality** (correct).  
- **CO10-008:** `a AND f` → **@example/sdk-tooling** (correct).  
- **CO10-005:** Default applies to non-`.py` files not under `payments` → **@example/payments** (assumed correct).  

**Uncertainty:**  
- The rule assumes **@example/payments** is correct for non-`.py` files not under `payments` or `generated`/`models`, but this lacks explicit feedback.  
- Cases where `payments` directories contain non-`.py` files (e.g., `README.md`) fall to **@example/payments**, which may or may not be correct.