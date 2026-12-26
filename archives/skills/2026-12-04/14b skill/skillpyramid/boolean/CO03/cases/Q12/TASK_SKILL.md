# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path in the repository based on CODEOWNERS rules, prioritizing conditions in a specific order and handling overrides for generated/v2/models directories.

## Possible Strategies
1. Evaluate the file path against condition a (immediate `payments` directory after `sdk/src/` or `sdk/tests/`).
2. If condition a is met, check for override conditions (generated, v2, or models at any depth) and assign to `@example/sdk-tooling` if present.
3. If condition a is not met, check condition b (path starts with `sdk/tests/`).
4. If neither a nor b is met, check for any occurrence of generated, v2, or models directories, or a `.py` filename.
5. Default to `@example/core` if no conditions are met.

## Retrieved Lessons
- **CO-co03-h08**: Immediate `payments` directory after `sdk/src/` or `sdk/tests/` assigns to `@example/payments`, but this can be overridden by deeper directory patterns.
- **CO-co03-h05**: Paths containing `generated`, `v2`, or `models` at any depth should be assigned to `@example/sdk-tooling` even if they match earlier conditions.
- **ordered-path-evaluation**: Conditions are evaluated in strict order (a → b → c/d/e/f), but override rules may modify this sequence based on CODEOWNERS policy.

## Execution Checklist
1. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?
   - If yes, proceed to check for override conditions (generated, v2, models) at any depth.
   - If override conditions are met, assign to `@example/sdk-tooling`.
   - If no override conditions, assign to `@example/payments`.
2. **If condition a is not met**, check condition b: Does the path start with `sdk/tests/`?
   - If yes, assign to `@example/quality`.
3. **If neither a nor b is met**, check for any occurrence of `generated`, `v2`, or `models` in the path, or if the filename ends with `.py`.
   - Assign to `@example/sdk-tooling` if any of these are present.
4. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Cautions
- Always evaluate conditions in the specified order (a → b → c/d/e/f) unless an override rule explicitly modifies the sequence.
- Override rules (e.g., `generated`, `v2`, `models`) may take precedence over earlier conditions, even if they are not explicitly part of the original condition order.
- Ensure that the presence of `payments` in deeper directories does not override the initial `payments` condition unless explicitly stated in the CODEOWNERS policy.

Current observations and environment feedback always override this skill.