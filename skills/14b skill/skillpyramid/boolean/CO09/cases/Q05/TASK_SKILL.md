# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on CODEOWNERS rules using structured condition evaluation.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, and composite) to determine the correct team label using the first matching rule. Prioritize condition **a** (payments directory) first, then **b** (test paths), then check for generated/models/v2 directories with .py files.

## Retrieved Lessons
- **CO-co09-h13**: Confirmed that paths starting with `sdk/src/payments` or `sdk/tests/payments` map to `@example/payments` and override other conditions like `generated`, `models`, or `.py` extensions.
- **CO-co09-h04**: Emphasized that condition **a** (payments directory) takes precedence over other directory patterns.
- **CO-co09-h10**: Highlighted that `generated`/`models` directories map to `@example/sdk-tooling`, but only when condition **a** is false.

## Execution Checklist
1. **Parse the file path** into directory components.
2. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
3. **If condition a is false**, check condition **b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
4. **If neither a nor b is true**, check for any directory component containing `generated`, `v2`, or `models` **and** a filename ending in `.py`. If true, assign to `@example/sdk-tooling`.
5. **If all conditions fail**, default to `@example/core`.

## Cautions
- Strictly follow the condition evaluation order: **a → b → composite**.
- Avoid assuming team mappings not explicitly defined in the rules.
- The presence of `generated`, `v2`, or `models` directories **only applies** if condition **a** is false.
- The default (`@example/core`) should only be used when all conditions explicitly fail.

Current observations and environment feedback always override this skill.