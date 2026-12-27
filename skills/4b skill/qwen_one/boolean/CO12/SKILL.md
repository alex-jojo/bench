

To determine the correct team for a given file path in the repository, we apply a set of structured conditions based on the directory structure and filename characteristics. Here's a concise skill derived from the observations and feedback provided:

---

### **Skill: Team Assignment Based on Path Structure**

1. **Check for 'payments' in the directory hierarchy**:
   - If the path contains a directory immediately after `sdk/src/` or `sdk/tests/` that is exactly `payments`, the team is **@example/payments**.

2. **Check for 'tests' prefix**:
   - If the path starts with `sdk/tests/`, the team is **@example/quality**.

3. **Check for 'generated' in the directory**:
   - If any directory component is `generated`, the team is **@example/core**.

4. **Check for 'v2' in the directory**:
   - If any directory component is `v2`, the team is **@example/sdk-tooling**.

5. **Check for 'models' in the directory**:
   - If any directory component is `models`, the team is **@example/core**.

6. **Default**:
   - If none of the above conditions are met, the team is **@example/sdk-tooling**.

---

### **Example Application**:
- **Path**: `sdk/tests/payments/v1/generated/models/refund.test.ts`  
  - Contains `generated` and `models` → **@example/core** (correct per feedback).
- **Path**: `sdk/src/payments/v1/custom/models/refund.ts`  
  - Contains `payments` in the directory → **@example/payments** (correct per feedback).
- **Path**: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`  
  - Contains `v2` and `generated` → **@example/sdk-tooling** (correct per feedback).

---

### **Unresolved Alternatives**:
- Conflicting cases where `generated` and `models` coexist in the path may require further clarification on priority between conditions.
- The presence of `v2` in the path may not always map to `@example/sdk-tooling` in all contexts, though this is consistent with observed feedback.

This skill provides a reliable framework for determining the team based on the path structure and filename characteristics.