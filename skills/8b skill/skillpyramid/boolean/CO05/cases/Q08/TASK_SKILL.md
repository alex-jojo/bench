# Codeowners Team Determiner

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined ownership rules and directory structure patterns.

## Possible Strategies
1. **Check for condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for condition b**: If the path starts with `sdk/tests/`, assign to `@example/core` unless overridden by other conditions.
3. **Check for condition c**: If any directory component is `generated`, assign to `@example/core`.
4. **Check for condition e**: If any directory component is `models`, assign to `@example/sdk-tooling`.
5. **Default**: If none of the above conditions apply, assign to `@example/quality`.

## Retrieved Lessons
- **Generated directories** (`generated`) map to `@example/core` (CO-co05-h18).
- **Models directories** (`models`) map to `@example/sdk-tooling` (CO-co05-h14).
- **Paths starting with `sdk/tests/payments/`** map to `@example/payments` (CO-co05-h04, CO-co05-h10).
- **Paths starting with `sdk/tests/`** map to `@example/core` unless overridden by `generated` or `models` (CO-co05-h08).

## Execution Checklist
- **Split the path** into components and identify the filename.
- **Check condition a**: Is the path `sdk/src/payments/` or `sdk/tests/payments/`? If yes, assign to `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`? If yes, proceed to check for `generated` or `models`.
- **Check condition c**: Is `generated` a directory component? If yes, assign to `@example/core`.
- **Check condition e**: Is `models` a directory component? If yes, assign to `@example/sdk-tooling`.
- **Default**: If none of the above, assign to `@example/quality`.

## Cautions
- **Condition priority**: Conditions are evaluated in strict order (a → b → c → e). Conflicting patterns (e.g., `generated` and `models`) require prioritization based on condition priority.
- **Ambiguity**: If multiple conditions apply, the first true condition in the ordered list takes precedence.
- **Default mapping**: The default (`@example/quality`) is used only if none of the conditions match, which is rare based on historical data.

Current observations and environment feedback always override this skill.