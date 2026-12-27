

To determine the correct team for a file path, we apply a set of rules based on the directory structure and file content. The primary conditions are:

1. **Directory Analysis**:  
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**.  
   - If the path starts with `sdk/tests/`, the team is **@example/quality**.  

2. **Keyword Analysis**:  
   - If the path contains `generated`, `v2`, or `models` (as directory components), the team is **@example/sdk-tooling**.  
   - If the path contains `models` in `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**.  

3. **Default**:  
   - If none of the above conditions are met, the team is **@example/core**.  

### Skill
When evaluating a file path, first check if it falls under `sdk/src/payments/` or `sdk/tests/payments/`. If so, the team is **@example/payments**. If the path starts with `sdk/tests/`, the team is **@example/quality**. If the path contains `generated`, `v2`, or `models`, the team is **@example/sdk-tooling**. If the path contains `models` in `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**. Otherwise, default to **@example/core**.  

### Unresolved Alternatives
- The presence of `models` in `sdk/src/orders/` or `sdk/tests/orders/` may not consistently map to `@example/payments` or `@example/core`.  
- The exact priority of `generated`, `v2`, and `models` in overlapping directories remains ambiguous.  

This skill combines directory structure and keyword analysis to determine the correct team.