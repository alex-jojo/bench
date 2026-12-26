

## Skill: Determining Team Ownership Based on Path Structure

### **Decision Procedure**
Evaluate the path in the following order of priority:

1. **Condition b (Path starts with `sdk/tests/`)**  
   - If true, assign to `@example/quality`.  
   - **Exception**: If the path contains a directory named `models` (condition e) or `generated` (condition c), override to `@example/payments`.  

2. **Condition a (Directory after `sdk/src/` or `sdk/tests/` is `payments`)**  
   - If true, assign to `@example/payments`.  
   - **Exception**: If the path contains `generated` (condition c), `v2` (condition d), or `models` (condition e), override to `@example/payments`.  

3. **Condition c (Directory contains `generated`)**  
   - If true, assign to `@example/payments`.  

4. **Condition d (Directory contains `v2`)**  
   - If true, assign to `@example/payments`.  

5. **Condition e (Directory contains `models`)**  
   - If true, assign to `@example/payments`.  

6. **Default (None of the above)**  
   - Assign to `@example/quality`.  

---

### **Guidance**
- **Priority Order**: Condition b > Condition a > Conditions c/d/e.  
- **Exceptions**: Overriding conditions (e.g., `models` or `generated`) apply only when explicitly stated in the rules.  
- **Unresolved Conflicts**:  
  - **Condition a vs. Condition b**: If a path satisfies both (e.g., `sdk/tests/payments/...`), condition b takes precedence.  
  - **Generated Directories**: While `generated` maps to `@example/payments` in some cases, its role in deeper nesting (e.g., `sdk/tests/payments/generated/...`) remains ambiguous.  
  - **Models and v2**: These conditions may override other rules, but their exact scope (e.g., nested directories) requires further validation.  

---

### **Example Applications**
- `sdk/tests/payments/v1/custom/models/refund.test.ts` → `@example/payments` (Condition b + e).  
- `sdk/src/payments/v1/generated/models/refund.py` → `@example/payments` (Condition a + c).  
- `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` → `@example/quality` (Condition b).  
- `sdk/src/orders/v2/generated/models/dispatch.ts` → `@example/payments` (Condition d + e).  

---

### **Unresolved Alternatives**
- **Condition a Override**: Could `sdk/tests/payments/...` paths be mapped to `@example/core` in some contexts?  
- **Generated Directories**: Does `generated` always map to `@example/payments`, or are there exceptions (e.g., `@example/sdk-tooling`)?  
- **Nested Conditions**: How do overlapping conditions (e.g., `v2` + `models`) interact in paths like `sdk/tests/payments/v2/models/...`?  

This skill prioritizes explicit rules while acknowledging ambiguities in edge cases. Further observations are needed to resolve conflicts.