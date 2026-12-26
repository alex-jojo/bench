# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path according to CODEOWNERS policy rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c, d, e, f) to determine team ownership using hierarchical rule matching. Prioritize conditions in the specified order.

## Retrieved Lessons
- **CO-co09-h02**: File paths starting with `sdk/tests/payments/` map to `@example/core`.
- **CO-co09-h06**: Paths containing `generated` directory map to `@example/sdk-tooling`.
- **CO-co09-h10**: Paths with `generated` or `models` directories map to `@example/sdk-tooling`.
- **CO-co09-h14**: Paths starting with `sdk/tests/` map to `@example/quality`.
- **CO-co09-h12**: Paths starting with `sdk/tests/` and containing `generated`, `models`, or `v2` with `.py` files map to `@example/sdk-tooling`.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`? If yes, assign to `@example/core`.
2. **Check condition b**: Does the path start with `sdk/tests/`? If yes:
   - If the path contains `generated`, `models`, or `v2` directories **and** ends with `.py`, assign to `@example/sdk-tooling`.
   - Otherwise, assign to `@example/quality`.
3. **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` directories **and** ends with `.py`? If yes, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above apply, assign to `@example/core`.

## Cautions
- Conditions must be evaluated in strict order. Later conditions are not checked if an earlier one is true.
- The presence of `payments` directories later in the path is ignored.
- The default team (`@example/core`) is only used when all conditions fail.
- Files in `sdk/tests/` with `generated`, `models`, or `v2` directories **and** `.py` filenames may override `@example/quality` in some cases (see CO-co09-h12).

Current observations and environment feedback always override this skill.