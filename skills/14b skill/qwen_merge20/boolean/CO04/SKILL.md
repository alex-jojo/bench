

### **Final Skill for Path-to-Team Mapping**

#### **Decision Procedure**
Evaluate the file path using the following ordered conditions and assign the corresponding team label. If none apply, use the default.

1. **Condition a (Payments Module):**  
   - **If** the path starts with `sdk/src/payments/` **or** `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), **assign** `@example/payments`.  
   - **Example:** `sdk/tests/payments/v2/generated/models/file.py` → `@example/payments` (condition a takes precedence over generated/models).

2. **Condition b (Test Suite):**  
   - **If** the path starts with `sdk/tests/` **and** condition a is **not** satisfied, **assign** `@example/quality`.  
   - **Example:** `sdk/tests/orders/v1/custom/models/file.py` → `@example/quality` (even if `generated`, `v2`, or `models` are present, condition b takes precedence).

3. **Condition c/d/e (Generated, v2, or Models):**  
   - **If** the path contains any of the following at any depth:  
     - `generated` (condition c),  
     - `v2` (condition d),  
     - `models` (condition e),  
     **assign** `@example/sdk-tooling`.  
   - **Example:** `sdk/src/orders/v1/generated/models/file.py` → `@example/sdk-tooling` (condition c and e are true, and conditions a/b are false).

4. **Default (Core Team):**  
   - **If** none of the above conditions are met, **assign** `@example/core`.  
   - **Example:** `sdk/src/core/v1/file.ts` → `@example/core` (no condition a/b/c/d/e applies).

---

### **Key Resolutions of Conflicts**
- **Condition a > b > c/d/e:**  
  - Condition a (payments module) always overrides condition b (test suite) and c/d/e (generated/v2/models).  
  - Condition b (test suite) overrides c/d/e (generated/v2/models) **only if** a is false.  
  - Example: A path like `sdk/tests/payments/v2/generated/models/file.py` is `@example/payments` (a is true), not `@example/quality` or `@example/sdk-tooling`.

- **Generated/v2/models (c/d/e) Only Apply if a/b are False:**  
  - If a path starts with `sdk/tests/` (condition b is true), the presence of `generated`, `v2`, or `models` does **not** override condition b.  
  - Example: `sdk/tests/orders/v1/generated/models/file.py` → `@example/quality` (condition b is true), not `@example/sdk-tooling`.

---

### **Unresolved Alternatives**
- **Interaction of c/d/e with condition a:**  
  - No evidence confirms whether `generated`, `v2`, or `models` in a payments module (e.g., `sdk/src/payments/v2/generated/models/file.py`) would override condition a.  
  - **Assumption:** Condition a remains valid even with c/d/e.

- **Files in `sdk/src/` with `.py` (condition f):**  
  - No explicit rule links `.py` files to a team unless they fall under c/d/e or a.  
  - Example: `sdk/src/core/v1/file.py` → `@example/core` (default), not `@example/sdk-tooling`.

---

### **Instance-Specific Guidance**
1. **Always prioritize condition a** (payments module) first.  
2. **If a is false**, check condition b (test suite).  
3. **If b is false**, check for any occurrence of `generated`, `v2`, or `models` (c/d/e).  
4. **Default to `@example/core`** if none of the above apply.  
5. **Avoid assuming** that `generated`, `v2`, or `models` override condition b unless explicitly tested.  

**Example Rule Application:**  
- `sdk/src/payments/v2/generated/models/file.py` → `@example/payments` (a is true).  
- `sdk/tests/orders/v1/generated/models/file.py` → `@example/quality` (b is true, a is false).  
- `sdk/src/core/v2/generated/models/file.py` → `@example/sdk-tooling` (c/d/e are true, a/b are false).  
- `sdk/src/core/v1/file.ts` → `@example/core` (default).