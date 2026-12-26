---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If yes, assign to `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If yes, assign to `@example/quality`.
3. If not, scan all directories for `generated`, `v2`, or `models` (conditions c/d/e) at any depth. If found, assign to `@example/sdk-tooling`.
4. If none of the above, default to `@example/core` (filename `.py` files default to `@example/core` unless overridden by earlier conditions).

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Priority
1. **Condition a**: Paths like `sdk/src/payments/` or `sdk/tests/payments/` → `@example/payments`
2. **Condition b**: Paths starting with `sdk/tests/` → `@example/quality`
3. **Conditions c/d/e**: Any directory named `generated`, `v2`, or `models` at any depth → `@example/sdk-tooling`
4. **Default**: If all conditions fail, use `@example/core` (`.py` files default to `@example/core` unless overridden by earlier conditions).

### Validation Steps
- Always verify condition a first for paths starting with `sdk/src/` or `sdk/tests/`.
- Treat `generated`, `v2`, or `models` directories as non-ownership indicators unless they appear before condition a in the path.
- Validate directory structure by splitting the path into components and checking exact matches.
- Ensure `.py` extensions are evaluated only after directory analysis.

## References
Consult a linked note when applicable to the current path.
