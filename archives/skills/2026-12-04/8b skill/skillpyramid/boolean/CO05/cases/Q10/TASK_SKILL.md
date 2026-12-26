# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on directory structure, prioritizing conditions in a specific order.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If condition a is not met, check if the path starts with `sdk/tests/` (condition b).
3. If neither a nor b is met, check for `generated`, `v2`, or `models` directories at any depth (condition c/d/e).
4. If all conditions fail, default to `@example/core` (filename ends with `.py`).

## Retrieved Lessons
- **Condition a** (payments directory) takes precedence over **condition b** (tests directory) and **condition c/d/e** (generated/v2/models). This is confirmed by multiple examples where paths under `sdk/tests/payments/` map to `@example/payments`.
- **Condition b** (starts with `sdk/tests/`) maps to `@example/quality`, but only if condition a is not satisfied.
- **Condition c/d/e** (generated/v2/models directories) map to `@example/sdk-tooling` if conditions a and b are not met.
- The **default** (`@example/core`) applies only when none of the conditions are satisfied, typically for `.py` files not matching other criteria.

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
  - If yes → Team: `@example/payments`
- **Check condition b**: Does the path start with `sdk/tests/`?
  - If yes → Team: `@example/quality`
- **Check condition c/d/e**: Are any directory components exactly `generated`, `v2`, or `models` at any depth?
  - If yes → Team: `@example/sdk-tooling`
- **Default**: If none of the above → Team: `@example/core` (if filename ends with `.py`)

## Cautions
- **Condition order is critical**: `a` > `b` > `c/d/e`. Always evaluate `a` first.
- **Generated/v2/models directories** do not override `payments` directory ownership.
- **Default applies only when all conditions fail**, and it is typically for `.py` files not matching other criteria.
- **Avoid assuming** nested directories override higher-level conditions unless explicitly stated.

Current observations and environment feedback always override this skill.