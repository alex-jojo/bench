# Team Determination for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path by first checking for the `payments` directory under `sdk/src/` and then evaluating the `sdk/tests/` prefix.

## Possible Strategies
1. Check if the file path starts with `sdk/src/payments/` (condition a). If true, assign `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/sdk-tooling`.
3. If conditions a and b are false, check for `generated` (c), `v2` (d), or `models` (e) directories at any depth. If any are found, assign the corresponding team.
4. If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- **payments-directory-check**: Prioritizes `sdk/src/payments/` paths for `@example/payments`.
- **CO-co10-h01**: Uses `payments-directory-check` for paths starting with `sdk/src/payments/`.
- **CO-co10-h12**: Validates `payments-directory-check` for `sdk/src/payments/` paths.

## Execution Checklist
- Split the file path on `/` to identify components.
- Check if the path starts with `sdk/src/payments/` (e.g., `sdk/src/payments/v1/generated/codecs/refund_codec.ts`).
- If true, assign `@example/payments`.
- If false, check if the path starts with `sdk/tests/` (e.g., `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`).
- If true, assign `@example/sdk-tooling`.
- If false, check for `generated`, `v2`, or `models` directories at any depth (e.g., `generated/models/file.py`).
- If any are found, assign the corresponding team.
- If none of the conditions are met, default to `@example/core`.

## Cautions
- Conditions are evaluated in strict order. `generated` (c) and `models` (e) do not override condition a.
- File extensions (e.g., `.ts`, `.py`) do not influence team determination.
- Ensure the path is split correctly on `/` to avoid misinterpretation of directory components.
Current observations and environment feedback always override this skill.