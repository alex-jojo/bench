

To determine the correct team for a file path in this repository, we apply a set of structured rules based on the directory and filename components. The goal is to classify the file into one of four teams: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`.

---

### **Rules for Team Assignment**

1. **Payments Team (`@example/payments`)**  
   - If the path starts with `sdk/tests/payments/` or `sdk/src/payments/`, the team is **payments**.

2. **Quality Team (`@example/quality`)**  
   - If the path starts with `sdk/tests/orders/` or `sdk/src/orders/`, and **none** of the following conditions are met:
     - The directory contains `generated`
     - The directory contains `v2`
     - The directory contains `models`
   - Then the team is **quality**.

3. **SDK-Tooling Team (`@example/sdk-tooling`)**  
   - If the path starts with `sdk/tests/orders/` or `sdk/src/orders/`, and **any** of the following conditions is met:
     - The directory contains `generated`
     - The directory contains `v2`
     - The directory contains `models`
   - Then the team is **sdk-tooling**.

4. **Core Team (`@example/core`)**  
   - If none of the above conditions apply, and the filename ends with `.py`, the team is **core**.
   - If none of the above conditions apply, and the filename does **not** end with `.py`, the team is **core**.

---

### **Skill Induction**

From the provided examples, the following pattern emerges:

- **Payments** is assigned when the path is in `sdk/tests/payments/` or `sdk/src/payments/`.
- **Quality** is assigned when the path is in `sdk/tests/orders/` or `sdk/src/orders/`, but **does not** contain `generated`, `v2`, or `models`.
- **SDK-Tooling** is assigned when the path is in `sdk/tests/orders/` or `sdk/src/orders/`, and **does contain** `generated`, `v2`, or `models`.
- **Core** is assigned when none of the above apply, and the filename ends with `.py`.

This classification is consistent with the feedback provided in the examples, where certain paths were correctly classified as `@example/payments`, `@example/sdk-tooling`, or `@example/quality`.

---

### **Instance-Specific Guidance**

- **Payments** is always prioritized when the path starts with `sdk/tests/payments/` or `sdk/src/payments/`.
- **SDK-Tooling** is assigned when the path starts with `sdk/tests/orders/` or `sdk/src/orders/` and includes `generated`, `v2`, or `models` in the directory.
- **Quality** is assigned when the path starts with `sdk/tests/orders/` or `sdk/src/orders/` and **does not** include `generated`, `v2`, or `models`.
- **Core** is the fallback when none of the above apply, especially if the filename ends with `.py`.

---

### **Final Skill**

```markdown
To determine the correct team for a file path:

1. **Check if the path starts with `sdk/tests/payments/` or `sdk/src/payments/`**: If yes, assign `@example/payments`.
2. **If the path starts with `sdk/tests/orders/` or `sdk/src/orders/`**:
   - **If the directory contains `generated`, `v2`, or `models`**: Assign `@example/sdk-tooling`.
   - **If the directory does not contain `generated`, `v2`, or `models`**: Assign `@example/quality`.
3. **If none of the above apply**, and the filename ends with `.py`: Assign `@example/core`.
4. **Otherwise**, assign `@example/core`.
```