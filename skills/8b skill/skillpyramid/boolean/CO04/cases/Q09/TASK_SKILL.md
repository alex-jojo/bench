# File Path Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on predefined conditions and priority rules.

## Possible Strategies
1. **Check for payments directory** (condition a): If the path contains `payments` immediately after `sdk/src/` or `sdk/tests/`, assign to `@example/payments`.
2. **Check for test root** (condition b): If the path starts with `sdk/tests/`, evaluate further conditions.
3. **Check for v2, generated, or models directories** (conditions c/d/e): If any of these directories exist at any depth, assign to `@example/sdk-tooling`.
4. **Default to .py files** (condition f): If none of the above conditions apply and the filename ends with `.py`, assign to `@example/core`.

## Retrieved Lessons
- **Condition a (payments directory)**: Prioritize `@example/payments` over other conditions. Example: `sdk/tests/payments/...` → `@example/payments`.
- **Condition b (sdk/tests/)**: If the path starts with `sdk/tests/`, evaluate further. Example: `sdk/tests/orders/v2/...` → `@example/sdk-tooling` due to `v2`.
- **Condition c/d/e (generated/v2/models)**: These override earlier conditions if present. Example: `sdk/tests/orders/v2/...` → `@example/sdk-tooling` due to `v2`.
- **Default (filename ends with .py)**: Apply only if all prior conditions fail. Example: `file.py` → `@example/core`.

## Execution Checklist
- **Check for payments directory**: Does the path immediately after `sdk/src/` or `sdk/tests/` contain `payments`? If yes, select `@example/payments`.
- **Check for test root**: Does the path start with `sdk/tests/`? If yes, proceed to check for `generated`, `v2`, or `models` directories.
- **Check for v2, generated, or models**: Are any of these directories present at any depth in the path? If yes, select `@example/sdk-tooling`.
- **Default to .py files**: If none of the above apply and the filename ends with `.py`, select `@example/core`.

## Cautions
- **Condition priority**: Conditions are evaluated in order (a → b → c/d/e). Ensure `@example/payments` is not overridden by later conditions.
- **Generated/v2/models override**: These directories take precedence over `sdk/tests/` if present.
- **.py files**: Only apply the default if all prior conditions fail and the filename ends with `.py`.

Current observations and environment feedback always override this skill.