# Determine Team by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership based on the file path's directory structure and filename.

## Possible Strategies
Evaluate the file path against specific directory and filename conditions to assign the correct team. Check for "payments" directory, "tests/" prefix, "generated" directory, "v2" directory, "models" directory, and ".py" filename in order of priority.

## Retrieved Lessons
- **CO-co08-h01**: If the path contains a `v2` directory, the team is `@example/core`.
- **CO-co08-h15**: If the path starts with `sdk/tests/`, the team is `@example/quality`.
- **CO-co08-h13**: If the path contains a `models` directory, the team is `@example/sdk-tooling`.
- **CO-co08-h09**: Use directory-structure-analysis to evaluate conditions in order (a > b > c > d > e > f).

## Execution Checklist
1. **Check for "payments" directory**: The directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → `@example/payments`.
2. **Check for "tests/" prefix**: The path starts with `sdk/tests/` → `@example/quality`.
3. **Check for "generated" directory**: Any directory component is `generated` → `@example/sdk-tooling`.
4. **Check for "v2" directory**: Any directory component is `v2` → `@example/core`.
5. **Check for "models" directory**: Any directory component is `models` → `@example/sdk-tooling`.
6. **Check for ".py" filename**: The filename ends with `.py` → `@example/sdk-tooling`.

## Cautions
- Conditions must be evaluated in strict order (a > b > c > d > e > f).
- "payments" directory must be immediately after `sdk/src/` or `sdk/tests/`.
- "generated", "v2", and "models" can appear at any depth.
- If no conditions are met, default to `@example/core` if no other conditions apply.

Current observations and environment feedback always override this skill.