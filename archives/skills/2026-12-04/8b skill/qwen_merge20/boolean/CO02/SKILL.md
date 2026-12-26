

## Skill Induction

**Decision Procedure**  
1. **Check condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.  
3. **Check condition c**: If the path contains `generated` (at any depth), assign to `@example/quality`.  
4. **Check condition d**: If the path contains `v2` (at any depth), assign to `@example/core`.  
5. **Check condition e**: If the path contains `models` (at any depth), assign to `@example/core`.  
6. **Default**: If none of the above apply, assign to `@example/core`.  

**Instance-Specific Guidance**  
- **Priority**: Condition a (payments directory) overrides all other conditions.  
- **Overrides**:  
  - `generated` (condition c) takes precedence over `v2` (d) or `models` (e) if condition a or b is not met.  
  - `v2` (d) and `models` (e) map to `@example/core` unless condition a or b is satisfied.  
- **Unresolved**:  
  - Paths with `v2` or `models` in subdirectories of `sdk/src/payments/` (e.g., `sdk/src/payments/v2/models/`) are still mapped to `@example/payments` due to condition a.  
  - The role of `models` in `sdk/tests/` directories (e.g., `sdk/tests/models/`) is ambiguous, as condition b (tests) takes precedence over condition e.  

**Example Application**  
For the path `sdk/src/payments/v2/custom/models/refund.ts`:  
- **Condition a** is satisfied (starts with `sdk/src/payments/`).  
- **Result**: Team is `@example/payments`.  

**Conflicts Resolved**  
- `v2` (d) and `models` (e) do not override condition a if it is met.  
- `generated` (c) overrides other conditions only if a or b are not met.  

**Final Skill**  
When evaluating a file path:  
1. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
2. Else, if the path starts with `sdk/tests/`, assign to `@example/quality`.  
3. Else, if the path contains `generated`, assign to `@example/quality`.  
4. Else, if the path contains `v2` or `models`, assign to `@example/core`.  
5. Else, default to `@example/core`.