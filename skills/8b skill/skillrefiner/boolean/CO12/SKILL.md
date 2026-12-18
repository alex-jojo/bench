---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


## Rules
1. **Condition d (v2 directory)**: If any directory component is exactly `v2`, map to `@example/core`. This takes precedence over condition a (payments directory) as confirmed by CO12/H08 and CO12/H14.
2. **Condition b (sdk/tests)**: If the path starts with `sdk/tests/`, map to `@example/quality`. This overrides condition a as shown in CO12/H17 and CO12/H20.
3. **Condition a (payments directory)**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, map to `@example/payments`. This is validated by CO12/H07 and CO12/H18, but may be overridden by earlier conditions.
4. **Condition c/d/e (generated, v2, models)**: If any directory component is exactly `generated`, `v2`, or `models`, map to `@example/core`. This is supported by CO12/H01 and CO12/H08, though CO12/H19 contradicts this mapping for certain paths.
5. **Default**: If none of the above conditions are met, use the default team `@example/sdk-tooling` as confirmed by CO12/H02.


## Key Observations
- **CO12/H08**: `v2` directory (d) maps to `@example/core`, overriding condition a.
- **CO12/H17**: `sdk/tests/` (b) maps to `@example/quality`, overriding condition a.
- **CO12/H06**: `payments` directory (a) maps to `@example/quality`, indicating a potential misalignment with expected mappings.
- **CO12/H02**: Default team `@example/sdk-tooling` is used when no conditions apply.
- **CO12/H19**: `v2` and `generated` directories (c/d/e) do not map to `@example/sdk-tooling`, suggesting a contradiction in condition 4.

