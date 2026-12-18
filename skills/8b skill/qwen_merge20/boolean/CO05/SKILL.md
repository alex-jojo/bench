

### Skill: Determine Team Ownership Based on Path Conditions

**Priority Order of Evaluation:**

1. **Condition a** (Payments Directory):  
   - **Rule**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, the team is **@example/payments**.  
   - **Override**: This condition takes precedence over all other conditions (including `generated`, `v2`, `models`, and `tests`).  
   - **Example**: `sdk/tests/payments/v2/generated/models/test_refund.py` → `@example/payments`.  

2. **Condition b** (Tests Root):  
   - **Rule**: If the path starts with `sdk/tests/`, the team is **@example/quality**.  
   - **Override**: This condition applies only if **condition a** is not met.  
   - **Example**: `sdk/tests/orders/v2/generated/models/test_dispatch.py` → `@example/quality`.  

3. **Condition c/d/e** (Generated, v2, or Models):  
   - **Rule**: If the path contains a directory named `generated`, `v2`, or `models`, the team is **@example/sdk-tooling**.  
   - **Override**: This condition applies only if **condition a** and **condition b** are not met.  
   - **Example**: `sdk/src/payments/v2/generated/codecs/refund_codec.ts` → `@example/sdk-tooling`.  

4. **Condition f** (Filename Ends with `.py`):  
   - **Rule**: If the filename ends with `.py`, the team is **@example/core**.  
   - **Override**: This condition applies only if **conditions a, b, and c/d/e** are not met.  
   - **Example**: `sdk/tests/payments/v1/models/test_refund.py` → `@example/core`.  

5. **Default**:  
   - **Rule**: If none of the above conditions are met, the team is **@example/core**.  
   - **Example**: `sdk/src/payments/v1/custom/test_refund.txt` → `@example/core`.  

---

### **Unresolved Conflicts and Alternatives**  
- **Conflict in H11**: The path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` satisfies **condition a** (payments directory) and **condition d** (v2). According to the skill above, **condition a** takes precedence, but the source claims **condition d** overrides it. This contradiction highlights a potential ambiguity in the evaluation order.  
- **Edge Case in H19**: The path `sdk/tests/payments/v2/custom/models/refund.test.ts` satisfies **condition a** and **condition b**. The skill prioritizes **condition a**, but the source suggests **condition b** takes precedence. This discrepancy may require further validation.  
- **Versioning in `v1`**: While `v2` is explicitly mapped to **@example/sdk-tooling**, the presence of `v1` in a path (e.g., `sdk/tests/payments/v1/models/test_refund.py`) does not trigger any rule, as per the skill. This remains an unresolved edge case.  

---

### **Instance-Specific Guidance**  
- Always evaluate **condition a** first to avoid overriding payments-specific ownership.  
- If **condition a** is not met, check **condition b** for `sdk/tests/` paths.  
- For paths with `generated`, `v2`, or `models` directories, prioritize **condition c/d/e** only if **conditions a and b** are false.  
- Use **condition f** (`.py` files) as a fallback, but ensure it does not override higher-priority conditions.  
- For paths not matching any explicit rule, default to **@example/core**.  

This skill balances the priority of conditions while resolving conflicts based on the majority of sources, though some edge cases remain unresolved.