# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into @example/payments, @example/quality, @example/sdk-tooling, or @example/core based on path structure rules

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b)
2. If not, check if payments directory exists immediately after `sdk/src/` or `sdk/tests/` (condition a)
3. If not, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to @example/core if all conditions fail

## Retrieved Lessons
- sdk-payments-tests: Prioritize test directories over payments, which override generated/v2/models, with core as default

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b)
- If not, check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
- If not, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
- If all conditions fail, default to @example/core

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones
- Filename extensions (e.g., `.py`) are irrelevant to team assignment
- Nested directories are evaluated for conditions at any depth

Current observations and environment feedback always override this skill.