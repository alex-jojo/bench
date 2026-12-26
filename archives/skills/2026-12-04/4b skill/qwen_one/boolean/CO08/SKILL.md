

To determine the correct team for a given file path, we apply a set of conditions in order, prioritizing the first applicable rule. The rules are structured as follows:

---

### **Conditions and Rules**

1. **Condition A**:  
   If the directory **immediately after** `sdk/src/` or `sdk/tests/` is **exactly `payments`**, then the team is **`@example/payments`**.

2. **Condition B**:  
   If the path **starts with `sdk/tests/`**, then the team is **`@example/payments`**.

3. **Condition C**:  
   If any directory component is **`generated`**, then the team is **`@example/sdk-tooling`**.

4. **Condition D**:  
   If any directory component is **`v2`**, then the team is **`@example/core`**.

5. **Condition E**:  
   If any directory component is **`models`**, then the team is **`@example/quality`**.

6. **Default**:  
   If none of the above conditions are met, the default team is **`@example/core`**.

---

### **Key Observations from Examples**

- **`sdk/tests/payments/...`** → **`@example/payments`** (Condition B applies).
- **`sdk/src/payments/...`** → **`@example/payments`** (Condition A applies).
- **`sdk/src/orders/v1/generated/...`** → **`@example/sdk-tooling`** (Condition C applies).
- **`sdk/src/payments/v2/custom/models/...`** → **`@example/quality`** (Condition E applies).
- **`sdk/tests/payments/v2/generated/models/...`** → **`@example/core`** (Condition D overrides E).

---

### **Skill Induction**

**Rule:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, or if the path starts with `sdk/tests/`, the team is **`@example/payments`**. If the path contains `generated`, the team is **`@example/sdk-tooling`**. If the path contains `v2`, the team is **`@example/core`**. If the path contains `models`, the team is **`@example/quality`**. Otherwise, the default is **`@example/core`**.

**Example:**  
- `sdk/src/payments/v1/custom/models/dispatch.py` → `@example/quality` (Condition E applies).
- `sdk/tests/payments/v2/custom/models/test_refund.py` → `@example/payments` (Condition B applies).

---

### **Final Answer**

For a given file path, apply the conditions in order and select the first applicable rule. If none apply, default to `@example/core`.