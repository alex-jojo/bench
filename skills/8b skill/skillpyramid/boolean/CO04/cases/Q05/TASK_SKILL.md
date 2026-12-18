# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using a priority-based condition evaluation system.

## Possible Strategies
1. **Check for Payments Module (Condition a)**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for Test Directories (Condition b)**: If the path starts with `sdk/tests/` but does not contain `generated`, `v2`, or `models` directories, assign to `@example/quality`.
3. **Check for Generated/V2/Models (Conditions c/d/e)**: If any of these directories exist in the path, assign to `@example/core`.
4. **Default (Condition f)**: If the filename ends with `.py` and no prior conditions apply, assign to `@example/sdk-tooling`.

## Retrieved Lessons
- **CO-co04-h09** and **CO-co04-h13**: Paths starting with `sdk/tests/payments/` (condition a) always map to `@example/payments`, overriding other conditions.
- **CO-co04-h08** and **CO-co04-h06**: Paths starting with `sdk/tests/` but without overriding directories (c/d/e) map to `@example/quality`.
- **CO-co04-h19**: Presence of `generated`, `v2`, or `models` directories (conditions c/d/e) maps to `@example/core`.
- **CO-co04-h15**: Filename ending with `.py` (condition f) maps to `@example/sdk-tooling` if no prior conditions apply.

## Execution Checklist
1. **Split the path** into components to identify directories and filename.
2. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - **Yes**: Assign to `@example/payments`.
   - **No**: Proceed to condition b.
3. **Check condition b**: Does the path start with `sdk/tests/` and lack `generated`, `v2`, or `models` directories?
   - **Yes**: Assign to `@example/quality`.
   - **No**: Proceed to conditions c/d/e.
4. **Check conditions c/d/e**: Are any of `generated`, `v2`, or `models` directories present in the path?
   - **Yes**: Assign to `@example/core`.
   - **No**: Proceed to condition f.
5. **Check condition f**: Does the filename end with `.py`?
   - **Yes**: Assign to `@example/sdk-tooling`.

## Cautions
- **Condition priority**: Conditions are evaluated in strict order (a → b → c/d/e → f). Earlier conditions override later ones.
- **Ambiguity**: Paths like `sdk/tests/payments/v2/generated/...` satisfy both condition a and c/d/e, but condition a takes precedence.
- **Edge Cases**: Untested scenarios (e.g., paths with nested `payments` directories) may require additional validation.

Current observations and environment feedback always override this skill.