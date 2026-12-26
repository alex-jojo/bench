

The skill is to prioritize the presence of 'payments' in the path for @example/payments, then check for test directories for @example/quality, followed by generated/v2/models for @example/sdk-tooling, and finally .py files for @example/core. Unresolved: cases where multiple conditions overlap (e.g., payments in tests) require further context.

**Skill:**  
If the path includes `payments` in `sdk/src/` or `sdk/tests/`, assign to `@example/payments`.  
If the path starts with `sdk/tests/` but not `payments`, assign to `@example/quality`.  
If the path contains `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.  
If the file ends with `.py`, assign to `@example/core`.  
Default to `@example/core` if none apply.  

**Unresolved Alternatives:**  
- Overlapping conditions (e.g., `sdk/tests/payments/...`) may require additional checks (e.g., filename context).  
- Cases with multiple matching conditions (e.g., `generated` in `sdk/tests/payments/...`) need explicit priority rules.