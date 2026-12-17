

## Merged Skill for Team Ownership Determination

### **Decision Procedure**
Evaluate the file path against the following ordered conditions to determine the owning team:

1. **Condition a (Payments Directory)**  
   If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the team is **@example/payments**.  
   - *Priority*: Highest. Overrides all other conditions.  
   - *Example*: `sdk/tests/payments/v2/generated/models/refund.test.ts` → **@example/payments**.

2. **Condition b (Tests Directory)**  
   If the path starts with `sdk/tests/` (but does not satisfy condition a), the team is **@example/quality**.  
   - *Priority*: Second.  
   - *Example*: `sdk/tests/orders/v1/test_dispatch.py` → **@example/quality**.

3. **Condition c/d/e (Generated, v2, or Models Directories)**  
   If any directory component is `generated`, `v2`, or `models` (at any depth), the team is **@example/sdk-tooling**.  
   - *Priority*: Third.  
   - *Example*: `sdk/src/orders/v2/generated/models/dispatch.py` → **@example/sdk-tooling**.

4. **Condition f (Filename Suffix)**  
   If the filename ends with `.py` (and none of the above conditions apply), the team is **@example/core**.  
   - *Priority*: Fourth.  
   - *Example*: `sdk/src/core/models/refund.py` → **@example/core**.

5. **Default**  
   If none of the above conditions apply, the default team is **@example/core**.  
   - *Example*: `sdk/src/core/refund.txt` → **@example/core**.

---

### **Unresolved Conflicts**
- **Condition b Mapping**: Some sources suggest `sdk/tests/` could map to `@example/core` (e.g., H07), but the majority of evidence (H06, H09, H17) confirms it maps to `@example/quality`. This remains untested for edge cases.  
- **Condition c/d/e Mapping**: While `generated`, `v2`, and `models` are typically mapped to `@example/sdk-tooling`, some sources (H15, H18) suggest `models` and `generated` might map to `@example/core`. This requires further validation.  
- **Default Team**: The default is often `@example/core`, but H05 explicitly states it could be `@example/payments` if none of a, b, or e apply. This inconsistency requires clarification.

---

### **Instance-Specific Guidance**
- **Always prioritize condition a** over all others.  
- **For paths starting with `sdk/tests/`**, use `@example/quality` unless overridden by condition a.  
- **Check for `generated`, `v2`, or `models`** directories before defaulting to `@example/core`.  
- **Treat `.py` files as a secondary indicator** for `@example/core` only if no other conditions apply.  

This structure ensures consistency with the majority of observed patterns while flagging unresolved ambiguities for further validation.