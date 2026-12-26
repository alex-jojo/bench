# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against ordered conditions to map to team labels, prioritizing earlier conditions over later ones. Use default if no conditions match.

## Possible Strategies
1. Check if path matches condition a (payments directory)
2. Check if path matches condition b (sdk/tests prefix)
3. Check for directory components matching c (generated), d (v2), or e (models)
4. Use default label (@example/core) if all conditions fail

## Retrieved Lessons
- Paths under `sdk/tests/payments/` (condition a) always map to `@example/payments`, overriding other conditions.
- `generated` directories (condition c) may map to `@example/payments` but this requires verification.
- `v2` directories (condition d) map to `@example/quality` when other conditions fail.
- `sdk/tests/` prefix (condition b) maps to `@example/quality` by default.
- The default label `@example/core` is used when no conditions match.

## Execution Checklist
- Check if path starts with `sdk/tests/payments/` → if yes, select `@example/payments`
- Check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- Check for `generated`, `v2`, or `models` directories at any depth → apply corresponding team mapping
- If no conditions match, select default `@example/core`

Cautions
- Condition order is critical - earlier conditions override later ones
- Default label is used only when no conditions match
- Conflicting mappings exist for `generated`/`v2` directories
- Verify against full rule set when multiple conditions might apply

Current observations and environment feedback always override this skill.