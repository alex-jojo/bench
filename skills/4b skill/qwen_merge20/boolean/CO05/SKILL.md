

**Skill**:  
If the path contains `sdk/src/payments/` as a direct subdirectory (ignoring deeper components like `v1`, `generated`, or `models`), the team is `@example/payments`. This condition takes precedence over others (e.g., `generated`, `v2`, or `models`). If the path starts with `sdk/tests/` and the immediate directory is `payments`, the team is also `@example/payments`. If none of these apply, the default is `@example/core`.  

**Instance-Specific Guidance**:  
- **Condition a** (payments directory after `sdk/src/` or `sdk/tests/`) is evaluated first. If true, the team is `@example/payments`.  
- **Condition c** (generated) or **condition e** (models) do not override condition a if it is met.  
- **Condition b** (path starts with `sdk/tests/`) is only relevant if condition a is not met.  
- The filename’s extension (e.g., `.py`) is irrelevant for team assignment.  

**Unresolved Alternative**:  
- If the path contains both `generated` and `payments` directories, the team may still be `@example/payments` if condition a is satisfied.  
- In cases where `v2` or `models` are present, the team could be `@example/sdk-tooling` or `@example/core`, but these are only valid if condition a is not met.  

**Final Answer**: `@example/payments`