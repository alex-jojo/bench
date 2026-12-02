

**Skill**:  
Evaluate the file path in the following order to determine the team:  
1. **Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
2. **Condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.  
3. **Condition c/d/e**: If the path contains `generated`, `v2`, or `models` at any depth, assign to `@example/sdk-tooling`.  
4. **Condition f**: If the filename ends with `.py`, assign to `@example/core`.  
5. **Default**: Assign to `@example/core` if none of the above apply.  

**Guidance**:  
- **Condition a** takes precedence over **b**, as supported by most examples (e.g., H01, H04, H08, H14, H20).  
- **Condition b** overrides **a** in paths like `sdk/tests/payments/...` (H03), but this is an exception and may require further validation.  
- **Condition c/d/e** (generated/v2/models) maps to `@example/sdk-tooling` unless overridden by higher-priority conditions.  
- **Condition f** (`.py` files) maps to `@example/core` unless a higher-priority condition applies.  

**Unresolved Alternatives**:  
- The interaction between **condition a** and **b** in paths like `sdk/tests/payments/...` remains ambiguous.  
- The role of **condition f** (`.py` files) in overriding other conditions is not fully tested.  
- Whether **condition e** (models) should map to `@example/core` or `@example/sdk-tooling` requires further validation.  

**Instance-Specific Notes**:  
- Prioritize **condition a** for paths under `sdk/src/payments/` or `sdk/tests/payments/`.  
- For paths starting with `sdk/tests/`, evaluate **condition b** before **condition a** to align with H03’s example, but this may conflict with other sources.  
- Use **condition c/d/e** to resolve ambiguity in paths with `generated`, `v2`, or `models` directories.