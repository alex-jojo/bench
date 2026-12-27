

To determine the correct team for each file path, we apply the following logic based on the given conditions and feedback from historical submissions:

---

### **Team Assignment Rules**
1. **Condition A (Priority 1):**  
   - If the directory **immediately after `sdk/src/` or `sdk/tests/`** is exactly `payments`, then the team is **`@example/payments`**.  
   - Example: `sdk/src/payments/...` or `sdk/tests/payments/...`.

2. **Condition B (Priority 2):**  
   - If the path **starts with `sdk/tests/`**, the team is **`@example/quality`**.

3. **Condition C (Priority 3):**  
   - If any directory component is exactly `generated`, the team is **`@example/core`**.

4. **Condition D (Priority 4):**  
   - If any directory component is exactly `v2`, the team is **`@example/sdk-tooling`**.

5. **Condition E (Priority 5):**  
   - If any directory component is exactly `models`, the team is **`@example/core`**.

6. **Default (Priority 6):**  
   - If none of the above conditions apply, the team is **`@example/core`**.

---

### **Key Observations from Feedback**
- **`@example/payments`** is correct when the path is in `sdk/src/payments/` or `sdk/tests/payments/` (Condition A).  
- **`@example/quality`** is correct when the path starts with `sdk/tests/` (Condition B).  
- **`@example/core`** is correct when the path contains `generated`, `models`, or `v2` (Conditions C, D, E).  
- **`@example/sdk-tooling`** is correct when the path contains `v2` (Condition D).

---

### **Skill Induction**
Based on the feedback and path patterns, the correct team assignment follows these rules:  
- **`@example/payments`** is assigned when the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`.  
- **`@example/quality`** is assigned when the path starts with `sdk/tests/`.  
- **`@example/core`** is assigned when the path contains `generated`, `models`, or `v2` in any directory component.  
- **`@example/sdk-tooling`** is assigned when the path contains `v2` in any directory component.  

This approach resolves ambiguity by prioritizing the presence of `payments` in the immediate parent directory, followed by `sdk/tests/`, and then other directory components like `generated`, `v2`, or `models`.

---

### **Example Application**
- **`sdk/src/payments/v1/generated/models/refund.py`** → **`@example/payments`** (Condition A).  
- **`sdk/tests/orders/v1/custom/models/test_dispatch.py`** → **`@example/core`** (Condition E).  
- **`sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`** → **`@example/core`** (Condition C).  
- **`sdk/src/orders/v2/generated/models/dispatch.ts`** → **`@example/payments`** (Condition A).  

This logic aligns with the feedback and ensures consistent team assignment based on directory structure and path patterns.