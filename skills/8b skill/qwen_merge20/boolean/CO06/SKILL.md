

To determine the correct team for a given file path, the following prioritized decision tree is applied based on the evaluation of the conditions and their precedence:

---

### **Decision Procedure**

1. **Condition a**:  
   If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**.  
   - This is the highest priority rule. It overrides all other conditions, including `b`, `c`, `d`, `e`, and `f`.  
   - Example: `sdk/tests/payments/v2/custom/models/refund.test.ts` → **@example/payments**.

2. **Condition b**:  
   If the path starts with `sdk/tests/` but does **not** match condition **a**, the team is **@example/quality**.  
   - This applies to test files outside of the `payments` directory.  
   - Example: `sdk/tests/orders/v1/generated/models/test_dispatch.py` → **@example/quality**.

3. **Condition c/d/e**:  
   If the path contains the directory `generated`, `v2`, or `models` (at any depth), the team is **@example/sdk-tooling**.  
   - This applies when none of the above conditions are met.  
   - Example: `sdk/src/orders/v2/generated/models/dispatch.py` → **@example/sdk-tooling**.

4. **Default**:  
   If none of the above conditions are met, the team is **@example/core**.  
   - This is the fallback for paths not matching any of the defined conditions.  
   - Example: `sdk/src/orders/v1/custom/models/dispatch.py` → **@example/core**.

---

### **Key Prioritization Rules**

- **Condition a** (payments directory) **always takes precedence** over all other conditions, including `b` (tests) and `c/d/e` (generated/v2/models).  
- **Condition b** (tests) is only valid if **condition a** is not met.  
- **Condition c/d/e** (generated/v2/models) is only valid if **conditions a and b** are not met.  
- **Condition f** (filename ends with `.py`) is **not explicitly used** in the three conditions but may influence the default or other rules in specific contexts (e.g., `sdk/tests/.../test_*.py` may map to `@example/quality` via condition `b`).

---

### **Unresolved Cases**

- **Overlap between `v2` and `payments`**:  
  Some paths (e.g., `sdk/src/orders/v2/...`) may satisfy both `v2` (condition `d`) and `payments` (condition `a`). However, **condition `a` always overrides `d`** due to its priority.  

- **Conflicting mappings for `generated`**:  
  Paths with `generated` may be mapped to `@example/sdk-tooling` (condition `c`) or `@example/core` (default) depending on the presence of other conditions.  

- **Ambiguity in `models`**:  
  While `models` (condition `e`) is mapped to `@example/quality` in some cases, it is not part of the three ordered conditions, so its influence is limited to the default or untested scenarios.

---

### **Final Skill**

If a file path satisfies **condition a** (i.e., starts with `sdk/src/payments/` or `sdk/tests/payments/`), the team is **@example/payments**.  
Otherwise, if it starts with `sdk/tests/`, the team is **@example/quality**.  
If it contains `generated`, `v2`, or `models` at any depth, the team is **@example/sdk-tooling**.  
If none of the above, the team is **@example/core**.  

This prioritization ensures consistency with historical observations and avoids conflicts between overlapping conditions.