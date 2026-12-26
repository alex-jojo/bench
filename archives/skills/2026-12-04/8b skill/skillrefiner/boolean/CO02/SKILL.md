name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Conditions
1. **Check for 'a' (sdk/src/payments/ or sdk/tests/payments/)**: If the path contains 'sdk/src/payments/' or 'sdk/tests/payments/', map to '@example/payments'.
2. **Check for 'b' (sdk/tests/)**: If the path starts with 'sdk/tests/', map to '@example/quality'.
3. **Check for 'd' (v2 directory)**: If any directory component is 'v2', map to '@example/core'.

### Default
If none of the above conditions are met, use '@example/core'.


### Priority Rules
- **Condition 'a' (payments directory)** takes precedence over all other conditions, including 'b' and 'd'.
- **Condition 'b' (sdk/tests/)** is evaluated after 'a' but before 'd' to ensure it does not override valid 'a' matches.
- **Condition 'd' (v2)** is only considered after 'a' and 'b' to avoid incorrect overrides.


### Guardrails
- **Do not evaluate 'c' (generated), 'e' (models), or 'f' (file extensions)** before 'a' or 'b' to prevent unintended team assignments.
- **Condition 'a' is non-negotiable**: If 'a' is satisfied, the default label is never used, and no other condition can override it.


### Example
- `sdk/src/payments/util.py` → '@example/payments' (condition 'a')
- `sdk/tests/test_payments.py` → '@example/quality' (condition 'b')
- `sdk/src/v2/models/file.py` → '@example/core' (condition 'd')
- `sdk/tests/generated/file.py` → '@example/quality' (condition 'b' overrides 'c')


### Notes
- 'v2' directories are only mapped to '@example/core' if they do not conflict with 'a' or 'b'.
- 'generated' or 'models' directories are never used to override 'a' or 'b' in this priority order.
