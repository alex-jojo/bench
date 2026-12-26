name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


### Conditions
1. **Condition b**: The path starts with `sdk/tests/` → @example/quality
2. **Condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → @example/payments
3. **Condition c/d/e**: Any directory component is exactly `generated`, `v2`, or `models` → @example/sdk-tooling
4. **Default**: @example/core


### Priority Rules
- Always evaluate condition b (test paths) first to override payments directory mappings
- Check condition a (payments directory) second
- Evaluate condition c/d/e (specialized directories) third
- Default to core for all other paths