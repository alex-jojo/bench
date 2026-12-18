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

## Conditions and Team Mapping
1. **Condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Maps to `@example/payments`. 
2. **Condition e**: A directory component is exactly `models`. Overrides condition b and maps to `@example/payments`. 
3. **Condition d**: A directory component is exactly `v2`. Maps to `@example/quality`. 
4. **Condition b**: The path starts with `sdk/tests/`. Maps to `@example/quality` unless overridden by condition e. 
5. **Condition c**: A directory component is exactly `generated`. Maps to `@example/payments`. 
6. **Condition f**: The filename ends with `.py`. Maps to `@example/core`. 

## Evaluation Order
Conditions are evaluated in the following priority: **a > e > d > b > c > f**. If none of these conditions apply, use the default.

## Default
If no conditions are met, the default team is `@example/core`.

