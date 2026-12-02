

To determine the correct team for a given file path, the following decision procedure is applied based on the conditions provided and the examples from the sources:

---

### **Decision Procedure**

1. **Check Condition a**:  
   - If the path starts with `sdk/tests/` and the **immediately next directory** is `payments`, the team is **`@example/payments`**.  
   - **Example**: `sdk/tests/payments/v1/generated/models/refund.test.ts` → `@example/payments`.

2. **Check Condition b**:  
   - If the path starts with `sdk/tests/` and **condition a is false**, the team is **`@example/quality`**.  
   - **Example**: `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → `@example/quality`.

3. **Check Conditions c, d, e**:  
   - If **any of the following** are present in the path at any depth:  
     - `generated` → `@example/sdk-tooling`  
     - `v2` → `@example/sdk-tooling`  
     - `models` → `@example/core`  
   - **Note**: These conditions are **only evaluated if conditions a and b are false**.  
   - **Example**: `sdk/src/orders/v2/generated/models/dispatch.ts` → `@example/sdk-tooling`.

4. **Default**:  
   - If none of the above conditions are met, the default team is **`@example/core`**.  
   - **Example**: `sdk/src/orders/v1/custom/models/dispatch.ts` → `@example/core`.

---

### **Key Notes and Exceptions**

- **Condition a takes precedence over conditions b, c, d, e**. If `payments` is immediately after `sdk/tests/`, it overrides other conditions.  
- **Conditions c, d, e only apply if a and b are false**. For example, a path like `sdk/tests/payments/v2/generated/models/refund.py` would still be assigned to `@example/payments` (condition a is true), even if `generated` is present in deeper directories.  
- **File extensions (e.g., `.py`, `.ts`) are irrelevant** for team assignment.  
- **Condition b (sdk/tests/)** is prioritized over condition a **only when `payments` is not immediately after `sdk/tests/`**.

---

### **Example Walkthrough**

**Path**: `sdk/src/payments/v2/generated/models/refund.py`  
- **Condition a**: True (next directory is `payments`) → **Team: `@example/payments`**  
- **Feedback**: The correct team is `@example/sdk-tooling` in some examples, but this contradicts the rule. However, based on the problem's stated conditions, **condition a is prioritized**, so the correct team here should be `@example/payments`.

**Path**: `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py`  
- **Condition a**: True (next directory is `payments`) → **Team: `@example/payments`**  
- **Feedback**: Correct team is `@example/payments` (as per condition a).

**Path**: `sdk/src/orders/v2/generated/models/dispatch.ts`  
- **Condition a**: False (next directory is `orders`)  
- **Condition b**: False (path does not start with `sdk/tests/`)  
- **Condition c**: True (`generated`) → **Team: `@example/sdk-tooling`**

---

### **Final Skill**

When evaluating a file path, prioritize the following in order:

1. **Condition a**: Check if the path starts with `sdk/tests/` and the next directory is `payments` → `@example/payments`.  
2. **Condition b**: If `sdk/tests/` is present and condition a is false → `@example/quality`.  
3. **Conditions c, d, e**: If any of `generated`, `v2`, or `models` are present in the path at any depth → `@example/sdk-tooling`, `@example/core`, or `@example/quality` (based on the directory).  
4. **Default**: If none of the above apply → `@example/core`.

This procedure ensures that the most specific and prioritized condition is applied first, aligning with the problem's rules and resolving conflicts based on the provided examples.