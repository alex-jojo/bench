

## Skill for Future Cases

**Decision Procedure**  
Evaluate the file path against the following conditions in order of priority. The first true condition determines the team:

1. **Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`.  
   - *Example*: `sdk/tests/payments/v1/models/refund.py` → `@example/payments`.  
   - *Exception*: Paths under `sdk/tests/payments/` override `sdk/tests/` (condition b).  

2. **Condition b**: If the path starts with `sdk/tests/`, the team is `@example/quality`.  
   - *Example*: `sdk/tests/orders/v1/test_dispatch_codec.py` → `@example/quality`.  
   - *Exception*: If condition a is met, it takes precedence.  

3. **Condition c/d/e**: If any directory component is `generated`, `v2`, or `models`, the team is `@example/core`.  
   - *Example*: `sdk/tests/payments/v2/generated/models/refund.test.ts` → `@example/core`.  
   - *Exception*: Condition a overrides this rule.  

4. **Default (condition f)**: If the filename ends with `.py`, the team is `@example/sdk-tooling`.  
   - *Example*: `sdk/src/payments/v1/models/refund.py` → `@example/sdk-tooling`.  
   - *Exception*: If condition a, b, or c/d/e is met, it takes precedence.  

**Instance-Specific Guidance**  
- **Priority**: Condition a > condition b > condition c/d/e > condition f.  
- **Edge Cases**:  
  - Paths under `sdk/tests/payments/` are always `@example/payments`, regardless of subdirectories.  
  - `generated`, `v2`, or `models` directories in `sdk/tests/` paths (e.g., `sdk/tests/payments/v2/generated/`) map to `@example/core` only if condition a is not met.  
  - `.py` files are assigned to `@example/sdk-tooling` unless another condition applies.  

**Unresolved Alternatives**  
- Could `generated` directories in `sdk/tests/` paths map to `@example/quality`?  
- Could `v2` directories in `sdk/src/` paths map to `@example/core`?  
- Does the presence of `.py` files override all other conditions?  

**Recommendation**  
Use the priority order explicitly: condition a first, then b, then c/d/e, then f. Validate with additional examples to resolve ambiguities in overlapping conditions.