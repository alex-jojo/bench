

**Skill:**  
Evaluate the path in the following order:  
1. **Condition a** (path starts with `sdk/src/payments/` or `sdk/tests/payments/`): Assign to `@example/payments`.  
2. **Condition b** (path starts with `sdk/tests/`): Assign to `@example/quality`.  
3. **Condition c/d/e** (any directory component is `generated`, `v2`, or `models` at any depth): Assign to `@example/sdk-tooling`.  
4. **Default (condition f)** (filename ends with `.py`): Assign to `@example/core`.  

**Guidance:**  
- **Priority order** ensures `@example/payments` overrides `@example/quality` and other teams.  
- **Generated**, `v2`, or `models` directories map to `@example/sdk-tooling` unless overridden by earlier conditions.  
- **Default** applies only if no prior conditions are met and the filename ends with `.py`.  

**Unresolved Alternatives:**  
- **Conflicting mappings** for `generated`, `v2`, or `models` (e.g., `@example/core` vs. `@example/sdk-tooling`) remain unresolved.  
- **Edge cases** (e.g., nested `payments` directories) may require further validation.  

**Example:**  
- `sdk/src/payments/v2/generated/file.py` → `@example/payments` (condition a).  
- `sdk/tests/orders/v1/generated/file.py` → `@example/quality` (condition b).  
- `sdk/src/orders/v2/models/file.py` → `@example/sdk-tooling` (condition c/d/e).  
- `sdk/src/orders/file.py` → `@example/core` (condition f).