

The correct team for a file path is determined by evaluating the following conditions in order: 

1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/payments`.  
2. **Condition b**: If the path starts with `sdk/tests/`, the team is `@example/quality`.  
3. **Condition c/d/e**: If the path contains `generated`, `v2`, or `models` in any directory, the team is `@example/sdk-tooling`.  
4. **Default**: If none of the above conditions are met, the team is `@example/core`.  

### Key Rules:
- **Condition a takes precedence** over all other conditions. If the directory after `sdk/src/` or `sdk/tests/` is `payments`, the team is `@example/payments`.  
- **Condition b** (path starts with `sdk/tests/`) is only checked if condition a is false.  
- **Conditions c/d/e** (directories `generated`, `v2`, or `models`) are checked only if both a and b are false.  
- **Default** is applied when none of the conditions are met.  

### Instance-Specific Guidance:
- Always check **condition a first** (directory after `sdk/src/` or `sdk/tests/` is `payments`).  
- If condition a is true, use `@example/payments`.  
- If condition a is false, check **condition b** (path starts with `sdk/tests/`).  
- If condition b is true, use `@example/quality`.  
- If condition b is false, check for **`generated`**, `v2`, or `models` in any directory.  
- If any of these are present, use `@example/sdk-tooling`.  
- If none of the conditions apply, default to `@example/core`.  

### Unresolved Alternatives:
- Conflicts between conditions (e.g., `sdk/tests/payments/` with `generated`/`v2`) may require further clarification, but condition a always takes precedence.  
- The presence of `models` in paths under `sdk/src/` or `sdk/tests/` does not override condition a unless the directory after `sdk/src/` or `sdk/tests/` is not `payments`.  

### Example:
For the path `sdk/tests/payments/v1/generated/models/refund.py`:  
- **Condition a** is true (directory after `sdk/tests/` is `payments`), so the team is `@example/payments`.  
- Even though `generated` and `models` are present, condition a is evaluated first.  

This skill ensures consistency with the problem's conditions and resolves conflicts based on the priority of conditions.