# Codeowner Determination by Directory Structure

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team based on directory structure and filename rules, following prioritized conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (condition a) → if true, assign `@example/payments`.
2. Check if the path starts with `sdk/tests/` (condition b) → if true, assign `@example/quality`.
3. Check if any directory component is `models` (condition e) → if true, assign `@example/core`.
4. Check if any directory component is `generated` (condition c) → if true, assign `@example/sdk-tooling`.
5. Check if any directory component is `v2` (condition d) → if true, assign `@example/core`.
6. Check if the filename ends with `.py` (condition f) → if true, assign `@example/core`.
7. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **CO-co06-h12**: Applies directory and filename rules to determine team ownership.
- **CO-co06-h11**: Assigns `sdk/tests/` paths to `@example/quality`.
- **CO-co06-h02**: Uses prioritized conditions (a → b → c → d → e → f) for team assignment.

## Execution Checklist
- Split the file path into components.
- Check if the path starts with `sdk/src/payments/` → if true, return `@example/payments`.
- Check if the path starts with `sdk/tests/` → if true, return `@example/quality`.
- Check if any directory component is `models` → if true, return `@example/core`.
- Check if any directory component is `generated` → if true, return `@example/sdk-tooling`.
- Check if any directory component is `v2` → if true, return `@example/core`.
- Check if the filename ends with `.py` → if true, return `@example/core`.
- If none of the above, return `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Ensure `models` directory takes precedence over other conditions.
- The filename suffix `.py` only overrides if no other conditions apply.
- Current observations and environment feedback always override this skill.