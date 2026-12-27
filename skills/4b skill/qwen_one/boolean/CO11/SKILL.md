

To determine the correct team ownership for each file path, we apply the following logic based on the provided rules and examples:

---

### **Rule Interpretation**
1. **Condition A**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, or any directory component after `sdk/src/` or `sdk/tests/` is `payments`, then the team is **@example/payments**.
2. **Condition B**: If the path starts with `sdk/tests/`, then the team is **@example/sdk-tooling**.
3. **Condition C**: If any directory component is `generated`, the team is **@example/core**.
4. **Condition D**: If any directory component is `v2`, the team is **@example/core**.
5. **Condition E**: If any directory component is `models`, the team is **@example/core**.
6. **Condition F**: If the filename ends with `.py`, the team is **@example/core**.
7. **Default**: If none of the above conditions apply, the team is **@example/quality** (based on observed patterns in the examples).

---

### **Key Observations**
- **`payments`** in the directory (after `sdk/src/` or `sdk/tests/`) strongly indicates **@example/payments**.
- **`generated`**, **`models`**, or **`v2`** in the directory or filename points to **@example/core**.
- **`sdk/tests/`** as the root of the path suggests **@example/sdk-tooling**.
- **`.py`** files are often associated with **@example/core**.
- **`orders`** in the path (not `payments`) often maps to **@example/quality**.

---

### **Skill Summary**
To determine the team for a file path:
1. **Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`** → **@example/payments**.
2. **If the path starts with `sdk/tests/`** → **@example/sdk-tooling**.
3. **If the path contains `generated`, `models`, or `v2`** → **@example/core**.
4. **If the filename ends with `.py`** → **@example/core**.
5. **Otherwise**, default to **@example/quality**.

This approach aligns with the observed patterns in the examples, ensuring consistency and accuracy in team assignment.