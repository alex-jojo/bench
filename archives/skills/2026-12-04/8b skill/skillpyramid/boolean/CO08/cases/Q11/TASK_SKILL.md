# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership using path-based rules mapping to team labels: @example/payments, @example/quality, @example/sdk-tooling, or @example/core.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. Check if path starts with `sdk/tests/` (condition b) → @example/quality
3. Check for `generated`, `v2`, or `models` directories (conditions c/d/e) → @example/sdk-tooling
4. Default to @example/core if none of the above conditions match

## Retrieved Lessons
- payments-directory-check: Prioritize condition a for payments-related paths

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → If yes, select @example/payments
- Check if path starts with `sdk/tests/` → If yes, select @example/quality
- Check for `generated`, `v2`, or `models` directories at any depth → If found, select @example/sdk-tooling
- If none of the above, default to @example/core

## Cautions
- Ensure path parsing correctly splits directories and filenames
- Verify that directory checks are case-sensitive
- The default @example/core applies only when no other conditions match
- Avoid assuming file extensions (like .py) override path-based rules

Current observations and environment feedback always override this skill.