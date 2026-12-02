# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and filename rules using prioritized condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/core`.
2. If not, check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign to `@example/payments`.
3. If not, check if any directory component is `generated` (condition c). If true, assign to `@example/quality`.
4. If not, check if any directory component is `v2` (condition d). If true, assign to `@example/core`.
5. If not, check if any directory component is `models` (condition e). If true, assign to `@example/sdk-tooling`.
6. If not, check if the filename ends with `.py` (condition f). If true, assign to `@example/core`.
7. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **CO-co09-h18**: Files in `sdk/tests/payments/` are assigned to `@example/payments`.
- **CO-co09-h10**: `generated` directories override lower-priority conditions when higher-priority conditions (like `sdk/tests/`) are not met.
- **CO-co09-h07**: `sdk/tests/` paths default to `@example/core` unless `payments` is in the directory.

## Execution Checklist
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Yes → Team: `@example/core`  
  - No → Proceed to condition a  
- **Check condition a**: Is the directory after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - Yes → Team: `@example/payments`  
  - No → Proceed to condition c  
- **Check condition c**: Does any directory component equal `generated`?  
  - Yes → Team: `@example/quality`  
  - No → Proceed to condition d  
- **Check condition d**: Does any directory component equal `v2`?  
  - Yes → Team: `@example/core`  
  - No → Proceed to condition e  
- **Check condition e**: Does any directory component equal `models`?  
  - Yes → Team: `@example/sdk-tooling`  
  - No → Proceed to condition f  
- **Check condition f**: Does the filename end with `.py`?  
  - Yes → Team: `@example/core`  
  - No → Default to `@example/core`

## Cautions
- Conditions are evaluated in strict priority order: `sdk/tests/` > `payments` > `generated` > `v2` > `models` > `.py`.
- `generated` directories override all conditions except `sdk/tests/`.
- The default (`@example/core`) is only used when none of the conditions are met.
- Always verify directory components at all depths, not just immediate parents.