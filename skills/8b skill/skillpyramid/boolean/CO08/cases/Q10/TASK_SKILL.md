# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename conventions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b)
2. If not, check for presence of `v2`, `models`, or `generated` directories at any depth (conditions c/d/e)
3. If none match, default to @example/core

## Retrieved Lessons
- Apply directory pattern matching with priority order to determine ownership
- Conditions are evaluated in strict order; earlier conditions override later ones
- Special handling for `v2` directories that override default behavior

## Execution Checklist
- Check if path starts with `sdk/tests/` → if yes, assign to @example/quality
- If not, check for `v2` directory → if found, assign to @example/payments
- If not, check for `models` directory → if found, assign to @example/quality
- If not, check for `generated` directory → if found, assign to @example/sdk-tooling
- If none match, default to @example/core

## Cautions
- Conditions must be evaluated in strict order; filename endings only apply if all directory conditions fail
- Special handling for `v2` directories that override default behavior
- Ensure directory checks are performed at any depth in the path

Current observations and environment feedback always override this skill.