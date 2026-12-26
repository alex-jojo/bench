# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path in the repository using the shared ordered-path-evaluation logic, which systematically applies conditions a through f in sequence to determine the correct team label.

## Possible Strategies
1. **Evaluate condition a**: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`. If true, assign to `@example/payments`.
2. **Evaluate condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Evaluate conditions c/d/e/f**: If any directory component is `generated`, `v2`, or `models` (conditions c, d, e) at any depth, assign to `@example/sdk-tooling` based on the first matching condition in the order c → d → e → f.
4. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Retrieved Lessons
- **CO-co03-h08** ensures that paths directly under the `payments` directory in `sdk/src/` or `sdk/tests/` are assigned to `@example/payments`.
- **CO-co03-h05** provides an override rule that assigns paths containing `generated`, `v2`, or `models` at any depth to `@example/sdk-tooling`, even if they match earlier conditions (a or b).
- **ordered-path-evaluation** ensures conditions are evaluated in sequence (a → b → c/d/e/f), with the first true condition determining the outcome.

## Execution Checklist
1. **Split the path** into components and identify the filename.
2. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
3. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
4. **Check for generated, v2, or models**: If any of these directories are present at any depth, assign to `@example/sdk-tooling`.
5. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Cautions
- **Generated/v2/models override**: Paths containing `generated`, `v2`, or `models` at any depth will override earlier conditions (a or b) and be assigned to `@example/sdk-tooling`.
- **Evaluation order**: Must strictly follow the sequence a → b → c/d/e/f. No condition should be evaluated after the first true match.
- **File extension**: The `.py` extension (condition f) is not a determining factor in this case but is checked as part of the conditions c/d/e/f sequence.

Current observations and environment feedback always override this skill.