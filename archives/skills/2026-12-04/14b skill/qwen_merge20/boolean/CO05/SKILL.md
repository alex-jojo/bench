

# Consolidated Skill for Path-to-Team Mapping

**Decision Procedure:**

1. **Check for SDK Tooling Conditions (c/d/e):**  
   - If the path contains **any directory** named `generated`, `v2`, or `models` at **any depth**, assign to `@example/sdk-tooling`.  
   - *Example:* `sdk/src/payments/v2/generated/models/refund.py` → `@example/sdk-tooling` (due to `v2` and `generated`).  

2. **Check for Payments Module (a):**  
   - If the directory **immediately after** `sdk/src/` or `sdk/tests/` is **exactly `payments`**, assign to `@example/payments`.  
   - *Example:* `sdk/tests/payments/v1/...` → `@example/payments` (due to `payments` directory).  

3. **Check for Test Suite (b):**  
   - If the path starts with `sdk/tests/` **and** does **not** satisfy condition (a), assign to `@example/quality`.  
   - *Example:* `sdk/tests/orders/v2/...` → `@example/quality` (test suite, no `payments` directory).  

4. **Default to Core Team:**  
   - If none of the above conditions apply, assign to `@example/core`.  
   - *Example:* `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` → `@example/core` (no `payments`, `generated`, `v2`, or `models`).  

---

**Key Rules and Precedence:**  
- **Condition (c/d/e)** takes **highest priority** (e.g., `generated`, `v2`, or `models` override `payments` or `tests`).  
- **Condition (a)** (payments module) is evaluated **after** (c/d/e) but **before** (b).  
- **Condition (b)** (test suite) applies **only if** (a) is not satisfied.  
- **`.py` files** are not explicitly prioritized unless paired with (c/d/e) (e.g., `@example/sdk-tooling` for `.py` files with `generated`/`models`/`v2`).  

---

**Unresolved Alternatives:**  
- **`@example/quality`** may apply to `.py` files in `sdk/tests/` without `generated`/`models`/`v2`, but no explicit feedback confirms this.  
- **`@example/core`** is the fallback for all other cases, including `sdk/src/` paths without `payments`/`generated`/`models`/`v2`.  

---

**Instance-Specific Guidance:**  
- Always prioritize **generated**, **v2**, or **models** in the path (conditions c/d/e) first.  
- Use **`payments`** (condition a) only when **not** overridden by c/d/e.  
- Assign **`@example/quality`** to **test files** in `sdk/tests/` **without** c/d/e.  
- Default to **`@example/core`** for all other cases.  

**Example Trajectories:**  
- `sdk/tests/payments/v2/generated/...` → `@example/sdk-tooling` (c/d/e).  
- `sdk/src/payments/v1/...` → `@example/payments` (a).  
- `sdk/tests/orders/v2/...` → `@example/quality` (b).  
- `sdk/src/orders/v1/custom/...` → `@example/core` (default).