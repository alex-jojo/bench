# Determine SDK Test Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership for files in `sdk/tests/` directory based on directory structure, prioritizing `@example/payments` for immediate payments directories, then `@example/sdk-tooling` for generated/v2/models directories, followed by `@example/quality` for general test paths, and defaulting to `@example/core`.

## Possible Strategies
Evaluate file paths in the following order:
1. Check if the immediate directory after `sdk/src/` or `sdk/tests/` is `payments` (fact **a**).
2. Check if any directory component is `generated`, `v2`, or `models` (facts **c**, **d**, **e**).
3. Check if the path starts with `sdk/tests/` (fact **b**).
4. Default to `@example/core` if none of the above apply.

## Retrieved Lessons
- **CO-co10-h16**: Prioritize immediate `payments` directory check before other conditions.
- **CO-co10-h10**: After checking for `payments`, look for `generated`, `v2`, or `models` directories to assign `@example/sdk-tooling`.
- **check-immediate-payments-directory**: Base rule for `@example/payments` assignment when the immediate directory is `payments`.

## Execution Checklist
1. Split the file path on `/` to identify directory components.
2. Check if the immediate directory after `sdk/src/` or `sdk/tests/` is `payments`:
   - If true, assign **@example/payments**.
3. If not, check if any directory component is `generated`, `v2`, or `models`:
   - If true, assign **@example/sdk-tooling**.
4. If not, check if the path starts with `sdk/tests/`:
   - If true, assign **@example/quality**.
5. If none of the above apply, assign **@example/core**.

## Cautions
- Always evaluate conditions in the specified order: **a** → **c/d/e** → **b** → **default**.
- Do not consider filename extensions (e.g., `.py`) or nested directories beyond the initial checks.
- Ensure that `@example/payments` takes precedence over all other conditions when applicable.

Current observations and environment feedback always override this skill.