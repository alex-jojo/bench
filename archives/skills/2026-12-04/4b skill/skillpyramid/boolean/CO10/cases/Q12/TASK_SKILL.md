# Determine Codeowners by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path by evaluating directory conditions and prefixes in order of precedence.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
2. If not, check for the `payments` directory under `sdk/src/` (condition a). If true, assign `@example/payments`.
3. If not, check for `v2` subdirectory (condition d) or `models` directory (condition e). If true, assign `@example/sdk-tooling`.
4. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **CO-co10-h10**: Prioritizes `sdk/tests/` paths for `@example/quality`.
- **CO-co10-h09**: Evaluates `sdk/src/payments/` before `sdk/tests/` but only if not overridden.
- **CO-co10-h05**: Maps `sdk/tests/` to `@example/quality` unless higher-priority conditions apply.

## Execution Checklist
- **Check if path starts with `sdk/tests/`**: The file path `sdk/tests/orders/v2/custom/codecs/test_dispatch_codec.py` satisfies this condition.
- **Assign team**: Based on condition b, the team is `@example/quality`.

## Cautions
- Conditions are evaluated in order of precedence. `sdk/tests/` takes priority over `sdk/src/payments/` or `v2` subdirectories.
- Verify directory components at all depths, not just immediate parents.
- File extensions (e.g., `.py`) do not influence team determination.
- Current observations and environment feedback always override this skill.