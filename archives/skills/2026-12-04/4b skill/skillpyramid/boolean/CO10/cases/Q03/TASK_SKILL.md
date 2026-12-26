# Team Determination for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for a file path by first checking for the `payments` directory under `sdk/src/` and then evaluating the `sdk/tests/` prefix.

## Possible Strategies
1. Check if the file path starts with `sdk/src/payments/` (condition a). If true, assign `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/sdk-tooling`.
3. If neither, check for directories like `generated` (c), `v2` (d), or `models` (e) at any depth.
4. If none match, default to `@example/core`.

## Retrieved Lessons
- **CO-co10-h01**: Uses `payments-directory-check` to confirm `@example/payments` for paths starting with `sdk/src/payments/`.
- **CO-co10-h12**: Ensures `payments-directory-check` is evaluated first in the hierarchy.
- **CO-co10-h20**: Delegates to `payments-directory-check` for paths starting with `sdk/src/payments/`.

## Execution Checklist
- **Check path structure**: Verify the file path starts with `sdk/src/payments/`.
- **Confirm condition a**: The path `sdk/src/payments/v1/custom/codecs/refund_codec.py` meets condition a (starts with `sdk/src/payments/`).
- **Assign team**: Based on condition a, assign `@example/payments`.
- **No further checks**: Since condition a is satisfied, no other conditions (b, c, d, e) are needed.

## Cautions
- Ensure the path is correctly split and conditions are evaluated in order.
- Avoid conflicts between directory checks (e.g., `sdk/tests/` overrides `sdk/src/payments/` if both are present).
- File extensions (e.g., `.py`) do not influence team determination.
- Current observations and environment feedback always override this skill.