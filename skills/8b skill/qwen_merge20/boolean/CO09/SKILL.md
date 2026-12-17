

**Skill**:  
Evaluate the path in the following order:  
1. **Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
2. **Condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.  
3. **Condition c/d/e**: If the path contains `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.  
4. **Default**: If none of the above, assign to `@example/core`.  

**Guidance**:  
- **Condition a** takes precedence over `sdk/tests/` paths, even if they include `v2` or `models`.  
- **Condition b** overrides other directory-based conditions (e.g., `generated`, `v2`, `models`) when the path starts with `sdk/tests/`.  
- **Condition c/d/e** applies to paths with `generated`, `v2`, or `models` directories but only if conditions a and b are false.  
- The filename's extension (e.g., `.py`) is not explicitly evaluated unless it triggers the default rule.  

**Unresolved Alternatives**:  
- Could `v2` or `models` directories in `sdk/tests/` paths trigger `@example/sdk-tooling`? No, as condition b takes precedence.  
- Could `generated` directories outside `sdk/tests/` map to `@example/core`? Unresolved; further examples are needed.  

**Instance-Specific Guidance**:  
- Always check **condition a** first, as it explicitly defines ownership for `payments`-related paths.  
- For `sdk/tests/` paths, **condition b** ensures `@example/quality` unless overridden by `payments` (condition a).  
- **Condition c/d/e** is critical for `sdk-tooling` ownership but only if higher-priority conditions are false.  
- The default (`@example/core`) applies to all paths not meeting the above criteria, including non-.py files.