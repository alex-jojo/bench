# Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path based on predefined conditions evaluated in order of precedence.

## Possible Strategies
1. Check if the path meets condition a (payments directory under sdk/src/).
2. If not, check if the path starts with sdk/tests/ (condition b).
3. If not, check for any of c (generated), d (v2), or e (models) directories at any depth.
4. If none match, apply the default team.

## Retrieved Lessons
- **path-team-determination**: Uses strict condition order evaluation.
- **CO-co07-h16**: Handles sdk/tests/ prefix correctly.
- **CO-co07-h14**: Applies first true condition logic.

## Execution Checklist
- Split the path into components.
- Check if the directory immediately after `sdk/src/` is exactly `payments`. If true, return `@example/payments`.
- If not, check if the path starts with `sdk/tests/`. If true, return `@example/quality`.
- If not, check if any directory component is exactly `generated`, `v2`, or `models` at any depth. If true, return `@example/core`.
- If none of the above conditions are met, return the default team `@example/core`.

## Cautions
- Conditions must be evaluated in strict order. Generated directories (c) may appear at any depth, not just immediate parent.
- Filename endings (f) are not part of the primary evaluation but may influence fallback decisions.
- Current observations and environment feedback always override this skill.