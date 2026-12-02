

To determine the correct team for a given file path in this repository, we follow a **priority-based evaluation order** of conditions, as derived from the historical observations and resolved ambiguities. The conditions are evaluated in the following **fixed order**:

---

### **Decision Procedure**

1. **Check for Condition a**  
   - **Condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.  
   - **Matches**: Paths like `sdk/src/payments/...` or `sdk/tests/payments/...`.  
   - **Team**: `@example/payments`  
   - **Priority**: Highest. Overrides all other conditions (including `generated`, `v2`, `models`).  
   - **Example**: `sdk/src/payments/v1/generated/models/refund.py` → `@example/payments` (condition a overrides `generated`/`models`).

2. **Check for Condition b**  
   - **Condition b**: The path starts with `sdk/tests/`.  
   - **Matches**: Paths like `sdk/tests/...`.  
   - **Team**: `@example/quality`  
   - **Priority**: Second. Overrides `generated`, `v2`, `models`, and `core` if not overridden by condition a.  
   - **Example**: `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → `@example/quality` (condition b overrides `generated`/`models`).

3. **Check for Condition c/d/e**  
   - **Condition c**: Any directory component is exactly `generated`.  
   - **Condition d**: Any directory component is exactly `v2`.  
   - **Condition e**: Any directory component is exactly `models`.  
   - **Matches**: Paths like `sdk/src/payments/v2/generated/...`, `sdk/tests/models/...`, etc.  
   - **Team**: `@example/sdk-tooling`  
   - **Priority**: Third. Overrides `core` but is **overridden by conditions a and b** if they are true.  
   - **Example**: `sdk/src/payments/v2/generated/codecs/refund_codec.ts` → `@example/sdk-tooling` (condition c overrides `payments` only if condition a is not met).

4. **Default (Condition f)**  
   - **Condition f**: The filename ends with `.py`.  
   - **Matches**: Files like `file.py`.  
   - **Team**: `@example/core` (if none of the above conditions apply).  
   - **Priority**: Last. Used only if conditions a, b, c/d/e are all false.  
   - **Example**: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` → `@example/core` (no other conditions match).

---

### **Unresolved Ambiguities**

- **Condition c vs. a**: While condition a is **explicitly prioritized** over c/d/e in most cases, **H11** suggests that `generated` (c) can override `payments` (a) if condition a is not explicitly met. This is **not consistent** with the broader pattern and is considered an **unresolved alternative**.
- **Condition d vs. a**: Similarly, `v2` (d) can override `payments` (a) in some cases (e.g., H19), but this is **not universally validated**.
- **Condition f (`.py`)**: While condition f maps to `core`, it is **not explicitly tested** in all cases and may be overridden by other conditions.

---

### **Instance-Specific Guidance**

- **Prioritize condition a** first, even if the path contains `generated`, `v2`, or `models` directories.  
- **If condition a is not met**, check condition b (tests) next.  
- **If neither a nor b is met**, check for `generated`, `v2`, or `models` (conditions c/d/e).  
- **If none apply**, default to `@example/core`.  

---

### **Final Skill**

When evaluating a file path, apply the following rules in order:

1. **If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`** → `@example/payments` (highest priority).
2. **If the path starts with `sdk/tests/`** → `@example/quality` (second priority).
3. **If any directory component is `generated`, `v2`, or `models`** → `@example/sdk-tooling` (third priority).
4. **Otherwise**, if the filename ends with `.py` → `@example/core` (default).

This ensures consistency with the majority of observed cases, including the prioritization of `payments` and `tests` directories over `generated`, `v2`, or `models`.