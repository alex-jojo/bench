

**Skill:**  
If the path starts with `sdk/src/payments/` (immediately after `sdk/src/`), the team is `@example/payments`. If `models` or `generated` directories are present, they do not override condition a. However, if the path includes `generated` and `models` and the first true condition is `models` (condition e), the team is `@example/core`.  

**Instance-Specific Guidance:**  
- **Prioritize condition a** (directory after `sdk/src/` is `payments`) over other conditions.  
- If `models` is present in the directory (condition e), it overrides condition a only if the path does not start with `sdk/src/payments/`.  
- The presence of `generated` (condition c) or `v2` (condition d) does not override condition a unless the path starts with `sdk/tests/` (condition b).  
- The default (`@example/core`) applies only if none of the conditions are met.  

**Answer:** `@example/payments`