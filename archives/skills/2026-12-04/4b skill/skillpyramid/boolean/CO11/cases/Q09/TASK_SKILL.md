# File Team Identifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file based on its path, following the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign `@example/payments`.
2. If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.
3. If any directory component is `generated` (condition c), assign `@example/quality`.
4. If any directory component is `v2` (condition d), assign `@example/core`.
5. If any directory component is `models` (condition e), assign `@example/sdk-tooling` if the filename ends with `.py`; otherwise, assign `@example/core`.
6. If none of the above conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co11-h15**: Prioritizes `payments` directory immediately after `sdk/src/` or `sdk/tests/` over deeper directories.
- **CO-co11-h06**: Assigns `@example/sdk-tooling` if the path contains `models` and the filename ends with `.py`.
- **CO-co11-h10**: Assigns `@example/quality` if the path starts with `sdk/tests/` or contains `generated` and `v2`.
- **CO-co11-h01**: Uses `payments-module-identifier` for paths starting with `sdk/src/payments/`.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? If yes, team is `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`? If yes, team is `@example/quality`.
- **Check condition c**: Does the path contain `generated` as a directory component? If yes, team is `@example/quality`.
- **Check condition d**: Does the path contain `v2` as a directory component? If yes, team is `@example/core`.
- **Check condition e**: Does the path contain `models` as a directory component? If yes, and the filename ends with `.py`, team is `@example/sdk-tooling`; otherwise, team is `@example/core`.
- **Default**: If none of the above conditions are met, team is `@example/core`.

## Cautions
- Ensure conditions are checked in order of priority (a → b → c → d → e).
- The `payments` directory must be the immediate child of `sdk/src/` or `sdk/tests/` for condition a to apply.
- The filename ending with `.py` is only relevant for condition e.
- Always verify the path structure against the repository's CODEOWNERS policy.