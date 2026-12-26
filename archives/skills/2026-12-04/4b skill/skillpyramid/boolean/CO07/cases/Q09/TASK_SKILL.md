# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team ownership for a file path based on the ordered conditions defined in the repository's CODEOWNERS policy.

## Possible Strategies
1. Split the file path into components starting from the root directory.
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
3. If condition a is not met, check if the path starts with `sdk/tests/` (condition b).
4. If conditions a and b are not met, check for the presence of `generated` (c), `v2` (d), or `models` (e) directories at any depth.
5. If none of the above conditions apply, default to `@example/core`.

## Retrieved Lessons
- **Condition a takes precedence** over other conditions when the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (CO-co07-h15, CO-co07-h01).
- **Condition b** (path starting with `sdk/tests/`) is only relevant when condition a is not met (CO-co07-h02).
- **Condition c** (presence of `generated`) maps to `@example/payments` in specific cases (CO-co07-h05).
- **Condition e** (presence of `models`) does not override condition a when `payments` is directly after `sdk/src/` (CO-co07-h15).

## Execution Checklist
- Split the path into components starting from the root.
- Check if the directory immediately after `sdk/src/` is `payments`:
  - If yes, return `@example/payments`.
  - If no, check if the path starts with `sdk/tests/`:
    - If yes, return `@example/quality`.
    - If no, check for `generated`, `v2`, or `models` directories at any depth:
      - If found, return corresponding team (e.g., `@example/payments` for `generated`).
      - If not found, default to `@example/core`.

## Cautions
- Ensure the path is split correctly, prioritizing the immediate directory after `sdk/src/` or `sdk/tests/`.
- Condition a always takes precedence over other conditions when applicable.
- The filename ending in `.py` (condition f) is irrelevant if condition a is met.
- Ambiguities in condition hierarchy (e.g., `generated/models/`) should be resolved by prioritizing condition a first.