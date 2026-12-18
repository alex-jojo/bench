# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against ordered conditions that prioritize directory structure over filename patterns.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If neither, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if all conditions fail

## Retrieved Lessons
- Uses directory structure analysis with prioritized condition checking (a > b > c/d/e)
- Filename patterns (f) only apply as default when all conditions fail
- Generated directories may appear at any depth but are secondary to primary directory structure

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select `@example/payments`
- If not, check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- If neither, check for any directory component being `generated`, `v2`, or `models` → if found, select `@example/sdk-tooling`
- If none of the above, select `@example/core` as default

## Cautions
- Condition order is critical: a > b > (c/d/e)
- Filename patterns (f) only apply as default when all conditions fail
- Generated directories may appear at any depth but are secondary to primary directory structure

Current observations and environment feedback always override this skill.