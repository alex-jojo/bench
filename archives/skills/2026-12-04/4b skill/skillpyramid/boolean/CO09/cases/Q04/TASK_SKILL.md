# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/core`.
2. Check if the directory after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign `@example/payments`.
3. If condition a is false, check for any directory component that is `generated` (condition c). If true, assign `@example/quality`.
4. If condition c is false, check for any directory component that is `v2` (condition d). If true, assign `@example/core`.
5. If condition d is false, check for any directory component that is `models` (condition e). If true, assign `@example/sdk-tooling`.
6. If condition e is false, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co09-h13**: Prioritizes `payments` directory for `sdk/src/payments/` paths.
- **CO-co09-h18**: Assigns `@example/payments` to `sdk/tests/payments/` paths.
- **CO-co09-h20**: Uses `generated` directories to assign `@example/quality`.
- **CO-co09-h07**: Applies prioritized condition evaluation for team assignment.

## Execution Checklist
- **Check path start**: Does the path start with `sdk/tests/`? If yes, team is `@example/core`.
- **Check payments directory**: Is the directory after `sdk/src/` or `sdk/tests/` exactly `payments`? If yes, team is `@example/payments`.
- **Check generated directory**: Is there a directory component `generated`? If yes, team is `@example/quality`.
- **Check v2 directory**: Is there a directory component `v2`? If yes, team is `@example/core`.
- **Check models directory**: Is there a directory component `models`? If yes, team is `@example/sdk-tooling`.
- **Check filename**: Does the filename end with `.py`? If yes, team is `@example/core`.
- **Default**: If none of the above, team is `@example/core`.

## Cautions
- Conditions must be checked in strict priority order: `sdk/tests/` > `payments` directory > `generated` > `v2` > `models` > `.py`.
- `generated` directories override all except `sdk/tests/`.
- Default applies only if all conditions fail.
- The path `sdk/src/payments/v1/generated/codecs/refund_codec.ts` satisfies condition a (payments directory) and thus overrides condition c (generated directory).