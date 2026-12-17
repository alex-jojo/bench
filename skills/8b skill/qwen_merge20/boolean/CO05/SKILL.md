

To determine the team that owns a given file path in the repository, the following decision procedure is applied based on the prioritized conditions and their corresponding team assignments. The evaluation order and rules are derived from the most consistent and unambiguous patterns observed across the sources.

---

### **Decision Procedure**

1. **Check if the path starts with `sdk/tests/payments/`**  
   - **Condition a**: If the directory immediately after `sdk/tests/` is `payments`, the team is **@example/payments**.  
   - This condition takes precedence over all others.  
   - **Example**: `sdk/tests/payments/v1/generated/models/refund.test.ts` → **@example/payments**

2. **If condition a is not met, check if the path starts with `sdk/tests/`**  
   - **Condition b**: If the path begins with `sdk/tests/`, the team is **@example/quality**.  
   - This condition overrides any other conditions that may apply.  
   - **Example**: `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → **@example/quality**

3. **If conditions a and b are not met, check if the path contains any of the following directories**:  
   - **Condition c/d/e**: If the path includes a directory named `generated`, `v2`, or `models`, the team is **@example/sdk-tooling**.  
   - This condition applies regardless of the presence of other directories.  
   - **Example**: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` → **@example/sdk-tooling**

4. **If none of the above conditions are met, default to**  
   - **Default**: If the path does not match any of the above conditions, the team is **@example/core**.  
   - This includes files that do not match any of the directory rules and do not end with `.py`.  
   - **Example**: `sdk/src/orders/v2/custom/refund.py` → **@example/core**

---

### **Key Priorities and Exceptions**

- **Condition a (payments directory)** is the highest priority and overrides all other conditions.  
- **Condition b (sdk/tests/)** is the next priority, overriding conditions c/d/e if applicable.  
- **Condition c/d/e (generated/v2/models)** is evaluated after a and b but overrides them in specific cases (e.g., when `generated` is present in a path that also includes `payments`).  
- **Condition f (filename ends with .py)** is not explicitly addressed but falls under the default rule if no other conditions apply.

---

### **Unresolved Alternatives**

- **Conflict in condition b mapping**: Some sources suggest `sdk/tests/` maps to **@example/quality**, while others indicate **@example/core** or **@example/sdk-tooling**. This ambiguity requires further validation.  
- **Priority of c/d/e over a**: In cases where a path meets both condition a and c/d/e (e.g., `sdk/tests/payments/v2/generated/...`), the presence of `generated` or `v2` may override condition a. This is not universally confirmed but is supported by specific examples.  
- **Role of `models` directory**: Some sources map `models` to **@example/core**, while others suggest it maps to **@example/sdk-tooling**. This inconsistency requires clarification.

---

### **Instance-Specific Guidance**

- **Prioritize condition a** for paths starting with `sdk/tests/payments/` to ensure consistent mapping to **@example/payments**.  
- **Use condition b** for paths starting with `sdk/tests/` to map to **@example/quality**, unless overridden by higher-priority conditions.  
- **Check for generated/v2/models** after conditions a and b to map to **@example/sdk-tooling**.  
- **Default to @example/core** for paths that do not meet any of the above conditions.

---

### **Final Skill Summary**

If a path starts with `sdk/tests/payments/`, the team is **@example/payments**.  
If it starts with `sdk/tests/`, the team is **@example/quality**.  
If it contains `generated`, `v2`, or `models`, the team is **@example/sdk-tooling**.  
Otherwise, the default team is **@example/core**.