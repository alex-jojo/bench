---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

### Condition Mappings
- **Condition a**: If the directory after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
- **Condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
- **Condition c**: If any directory component is exactly `generated`, assign to `@example/sdk-tooling`.
- **Condition d**: If any directory component is exactly `v2`, assign to `@example/core`.
- **Condition e**: If any directory component is exactly `models`, assign to `@example/core`.
- **Default**: If none of the above, assign to `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

1. **Condition Priority**: Always check condition a (payments directory after `sdk/src/payments/` or `sdk/tests/payments/`) first. If satisfied, select `@example/payments`.
2. **Condition b Priority**: When the path starts with `sdk/tests/`, condition b (path starts with `sdk/tests/`) is checked second. This ensures `@example/quality` is applied when applicable.
3. **Directory Depth Check**: For conditions c (generated), d (v2), or e (models), scan all directory components at any depth. Example: `generated/models/file.py` → `@example/sdk-tooling`.
4. **File Type Check**: If the filename ends with `.py`, apply condition f only if no higher-priority conditions are met.
5. **Key Finding**: 'v2' in directory components directly determines team assignment. Always check for 'v2' as a directory component before other patterns.

## References
Consult a linked note when applicable to the current path.
