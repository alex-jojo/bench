# Determine Team by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file based on its path structure using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, evaluate for overrides.
2. Check if the path contains a `generated` directory (condition c). If true, assign to `@example/quality`.
3. Check if the path contains a `models` directory (condition e). If true, assign to `@example/core`.
4. If none of the above, use the default team `@example/core`.

## Retrieved Lessons
- **CO-co03-h10**: Uses condition b to check for `sdk/tests/` and overrides for `generated` or `models`.
- **CO-co03-h19-revised**: Assigns `@example/quality` for `generated` directories.
- **CO-co03-h13**: Uses `sdk/tests/payments/...` for `@example/payments`, but this path doesn't match.

## Execution Checklist
1. **Check path starts with `sdk/tests/`**:
   - Path: `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` → **True** (condition b).
2. **Check for `generated` directory**:
   - Path contains `generated` → **True** (condition c).
3. **Apply team based on condition c**:
   - `generated` directory → Assign to `@example/quality`.

## Cautions
- Conditions are evaluated in strict order. If `generated` is present, it overrides other conditions.
- Default team (`@example/core`) is used only if no conditions are met.
- Ensure the path is checked for all applicable conditions in sequence.

Current observations and environment feedback always override this skill.