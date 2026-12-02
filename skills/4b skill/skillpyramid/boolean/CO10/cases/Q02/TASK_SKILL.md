# Code Owners Determination for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path by first checking for the `payments` directory under `sdk/src/`, then evaluating the `sdk/tests/` prefix, followed by `generated/v2/models` directories, and finally `.py` files.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (uses `payments-directory-check`).
2. If not, check if the path starts with `sdk/tests/` (maps to `@example/sdk-tooling`).
3. If neither, check for `generated`, `v2`, or `models` directories at any depth.
4. If none of the above, default to `@example/core` if the filename ends with `.py`.

## Retrieved Lessons
- **payments-directory-check**: Confirms team as `@example/payments` when path starts with `sdk/src/payments/`.
- **CO-co10-h01**: Prioritizes `sdk/src/payments/` over `sdk/tests/` and other conditions.
- **CO-co10-h10**: Maps `sdk/tests/` paths to `@example/quality` if no higher-priority conditions are met.

## Execution Checklist
1. **Check directory structure**:
   - If path starts with `sdk/src/payments/`, assign `@example/payments`.
   - If path starts with `sdk/tests/`, assign `@example/sdk-tooling`.
2. **Check for `generated`, `v2`, or `models` directories**:
   - If any of these directories exist at any depth, assign team based on the first matching condition.
3. **Check filename**:
   - If filename ends with `.py` and no higher-priority conditions are met, assign `@example/core`.
4. **Default**:
   - If none of the above conditions are met, assign `@example/core`.

## Cautions
- Conditions must be checked in strict order: `payments` directory > `sdk/tests/` > `generated/v2/models` > `.py`.
- `generated`, `v2`, and `models` only apply if earlier conditions (like `payments` directory) are false.
- File extensions (e.g., `.py`) do not override directory-based team assignments unless no higher-priority conditions are met.

Current observations and environment feedback always override this skill.