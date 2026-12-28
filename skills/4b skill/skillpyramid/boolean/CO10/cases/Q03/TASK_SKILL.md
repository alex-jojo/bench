# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path based on the repository's CODEOWNERS rules, evaluating the path against specific conditions in order of priority.

## Possible Strategies
1. Split the file path into components starting from the root directory.
2. Check if the directory immediately after `sdk/src/` is `payments` (Condition a).
3. If Condition a is not met, check if the path starts with `sdk/tests/` (Condition b).
4. If Conditions a and b are not met, check for directories named `generated`, `v2`, or `models` at any depth (Conditions c, d, e).
5. If none of the above conditions are met, apply the default team.

## Retrieved Lessons
- **CO-co10-h20**: Condition a (payments directory) takes precedence over other conditions.
- **CO-co10-h12**: The directory structure immediately after `sdk/src/` determines the team, overriding deeper directories like `v2` or `generated`.
- **CO-co10-h06**: The presence of `v2` in the path overrides the default team, but this does not apply here as the path contains `v1`.

## Execution Checklist
- Split the path into components: `sdk/src/payments/v1/custom/codecs/refund_codec.py`
- Check if the directory after `sdk/src/` is `payments` → **Yes** (Condition a is satisfied)
- No need to evaluate other conditions as Condition a is the first valid rule
- Filename ends with `.py` (Condition f), but it is irrelevant here since Condition a is already met

## Cautions
- Always evaluate conditions in the specified order (a → b → c/d/e → default)
- Directory components at any depth (e.g., `v2`, `generated`, `models`) only matter if higher-priority conditions (like `sdk/src/payments/`) are not met
- The default team is `@example/payments` when none of the conditions apply, but this case is overridden by Condition a

Current observations and environment feedback always override this skill.