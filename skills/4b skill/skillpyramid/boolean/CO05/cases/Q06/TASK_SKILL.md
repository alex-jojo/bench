# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on directory structure and filename rules with prioritized condition checks.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign to @example/quality.
2. Check if any directory component is `generated` (condition c). If true, assign to @example/sdk-tooling.
3. Check if any directory component is `v2` (condition d). If true, assign to @example/core.
4. Check if any directory component is `models` (condition e). If true, assign to @example/core.
5. If none of the above, default to @example/core.

## Retrieved Lessons
- Prioritize directory structure over filename extensions (condition f).
- "generated" and "models" directories do not override condition a.
- Conditions must be evaluated in strict priority order: a → b → c → d → e → default.

## Execution Checklist
- Check if path starts with `sdk/tests/`: `sdk/src/orders/v1/custom/models/dispatch.py` → false.
- Check for directory `generated`: path contains `generated`? → false.
- Check for directory `v2`: path contains `v2`? → false.
- Check for directory `models`: path contains `models` → true. Assign to @example/core.

## Cautions
- Conditions must be evaluated in strict priority order.
- Filename extensions (e.g., `.py`) only affect condition f, not team assignment.
- Default applies only when none of the conditions are met.
- Current observations and environment feedback always override this skill.