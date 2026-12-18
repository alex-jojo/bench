

### Skill for Team Ownership Determination

**Decision Procedure**  
Evaluate the path against the following conditions in order. The first true condition determines the team. If none apply, use the default.  

1. **Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the team is **@example/payments**.  
   - *Example*: `sdk/tests/payments/v1/custom/models/test_dispatch.py` → @example/payments.  
   - *Priority*: Overrides all other conditions.  

2. **Condition b**: If the path starts with `sdk/tests/`, the team is **@example/quality**.  
   - *Example*: `sdk/tests/orders/v1/generated/models/test_dispatch.ts` → @example/quality.  
   - *Priority*: Overrides condition c/d/e.  

3. **Condition c/d/e**: If any directory component is `generated`, `v2`, or `models` (regardless of depth), the team is **@example/sdk-tooling**.  
   - *Example*: `sdk/src/orders/v2/generated/models/dispatch.ts` → @example/sdk-tooling.  
   - *Priority*: Overrides default.  

4. **Default**: If none of the above conditions are met, the team is **@example/core**.  
   - *Example*: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` → @example/core.  

---

### **Guidance**  
- **Condition a** takes precedence over all other conditions, including `sdk/tests/` (condition b) or `generated`/`v2`/`models` (condition c/d/e).  
- **Condition b** maps to `@example/quality` for paths starting with `sdk/tests/`, even if nested directories like `generated` or `models` exist.  
- **Condition c/d/e** maps to `@example/sdk-tooling` for paths containing `generated`, `v2`, or `models` directories. This overrides the default but does not override condition a or b.  
- **Default** applies only if none of the above conditions are satisfied.  

---

### **Unresolved Alternatives**  
1. **Generated directories**: While `generated` directories (condition c) map to `@example/sdk-tooling`, some examples (e.g., H10) suggest ambiguity. Further validation is needed for nested `generated` directories.  
2. **Condition b conflicts**: H05 claims `sdk/tests/` maps to `@example/core`, but most sources (e.g., H06, H08) align with `@example/quality`. This discrepancy requires clarification.  
3. **Model directories**: `models` (condition e) may overlap with `generated` or `v2` in some paths, but the current rules treat them as separate triggers for `@example/sdk-tooling`.  

---

### **Instance-Specific Notes**  
- Always prioritize **condition a** for paths under `sdk/src/payments/` or `sdk/tests/payments/`.  
- For `sdk/tests/` paths, use **condition b** to map to `@example/quality` unless overridden by higher-priority conditions.  
- Use **condition c/d/e** for paths containing `generated`, `v2`, or `models` directories.  
- Default to `@example/core` only when no other conditions apply.  

This skill balances the priority hierarchy and resolves conflicts observed in the sources while preserving flexibility for edge cases.