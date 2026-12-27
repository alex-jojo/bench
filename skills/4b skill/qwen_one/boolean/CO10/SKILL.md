

To determine the correct team for a file path based on the provided rules and examples, we can derive a structured approach by analyzing the conditions and their outcomes in the historical submissions. The key is to apply the conditions in order and use the first true condition to assign the label.

### Conditions and Rules

1. **Condition a**:  
   - **Check**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.  
   - **Label**: `@example/payments`  
   - **Example**: `sdk/src/payments/...` or `sdk/tests/payments/...` → Label is `@example/payments`.

2. **Condition b**:  
   - **Check**: If the path starts with `sdk/tests/` and the directory after `sdk/src/` is **not** `payments`.  
   - **Sub-check**: If the filename ends with `.test.ts`, then label is `@example/quality`.  
   - **Else**: Check if any directory component is `generated`, `v2`, or `models`.  
     - **If yes**: Label is `@example/sdk-tooling`.  
     - **Else**: Label is `@example/core`.

3. **Default**:  
   - If none of the above conditions apply, the default label is `@example/core`.

### Skill Induction

**Skill**:  
When evaluating a file path, first check if it starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, label it as `@example/payments`. If not, check if the path starts with `sdk/tests/` and the directory after `sdk/src/` is not `payments`. If true, further check the filename: if it ends with `.test.ts`, label it as `@example/quality`. If not, check for the presence of `generated`, `v2`, or `models` in any directory component. If found, label as `@example/sdk-tooling`. If none of the above, label as `@example/core`.

**Instance-Specific Guidance**:  
- **Payments**: Directly under `sdk/src/payments/` or `sdk/tests/payments/`.  
- **Quality**: Paths under `sdk/tests/` with `.test.ts` filenames.  
- **Sdk-Tooling**: Paths containing `generated`, `v2`, or `models` in any directory.  
- **Core**: All other cases not covered by the above conditions.

**Unresolved Alternatives**:  
- Cases where the path starts with `sdk/tests/` but the filename does not end with `.test.ts` and no `generated`, `v2`, or `models` are present may still fall under `@example/core` unless additional context is provided.  
- The exact mapping of `generated`, `v2`, and `models` to `@example/sdk-tooling` may vary based on the specific project structure.