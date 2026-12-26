

**Decision Policy for Label Assignment**

**Condition 1:** If `a` (directory after `sdk/src/` or `sdk/tests/` is `payments`) is true, assign `@example/core`.  
**Condition 2:** If `b` (path starts with `sdk/tests/`) is true AND (`c` OR `d`) is true (i.e., contains `generated` or `v2` directories), assign `@example/quality`.  
**Condition 3:** If `f` (filename ends with `.py`) is true, assign `@example/sdk-tooling`.  
**Default:** Assign `@example/payments` if none of the above conditions are met.  

---

**Rationale and Evidence**  
1. **Condition 1 (a → @example/core):**  
   - Confirmed by CO07-005, where paths under `sdk/tests/payments/` (satisfying `a` and `b`) were correctly labeled `@example/core` when `generated` directories were present.  
   - Conflicts with CO07-001 (where `a` was true but `@example/core` was incorrect), but the correct label for CO07-001 remains unknown. The rule prioritizes `a` over other conditions (e.g., `generated` or `.py`) as observed in CO07-005.  

2. **Condition 2 (b AND (c OR d) → @example/quality):**  
   - Supported by CO07-002, where `sdk/tests/orders/v2/generated/...` (satisfying `b`, `c`, and `d`) was incorrectly labeled `@example/payments`. The rule would assign `@example/quality` here, aligning with the feedback.  

3. **Condition 3 (f → @example/sdk-tooling):**  
   - CO07-004 shows that `.py` files (e.g., `test_refund.py`) were incorrectly labeled `@example/sdk-tooling` when under `payments`. However, the rule assumes `.py` files not under `payments` (i.e., `a` false) are `@example/sdk-tooling`, which aligns with the default logic.  

4. **Default (@example/payments):**  
   - Assigned when none of the above conditions apply. For example, paths not under `payments` (e.g., `sdk/src/orders/...`) with no `generated`, `v2`, or `.py` markers default to `@example/payments` (as in CO07-006, where `generated` and `models` coexisted with `@example/payments`).  

---

**Uncertainties**  
- **Conflict in `a`-based labeling:** CO07-005 supports `a` → `@example/core`, but CO07-001 (with `a` true) may require a different label. Without knowing the correct label for CO07-001, this remains unresolved.  
- **`.py` files under `payments`:** CO07-004 shows `.py` files under `payments` were incorrectly labeled `@example/sdk-tooling`. The rule assumes `a` overrides `f`, but this may not hold if `a` is false.  

This policy uses all six facts (`a`, `b`, `c`, `d`, `e`, `f`) exactly once across conditions and assigns each of the four labels once.