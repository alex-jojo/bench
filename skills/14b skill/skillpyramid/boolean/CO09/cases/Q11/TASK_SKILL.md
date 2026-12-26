# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in a repository based on CODEOWNERS policy rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership, defaulting to @example/core if no condition matches.

## Retrieved Lessons
- **CO-co09-h14**: Paths starting with `sdk/tests/` map to `@example/quality` due to ordered condition evaluation.
- **CO-co09-h07**: Test files in `sdk/tests/` with `generated`, `v2`, or `models` directories map to `@example/quality`.
- **CO-co09-h06**: Paths containing `generated` directories map to `@example/sdk-tooling` if condition b is false.
- **CO-co09-h10**: Files with `generated` or `models` directories map to `@example/sdk-tooling`, overriding other conditions.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - For this file: `sdk/tests/orders/...` → No (`orders` ≠ `payments`).

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Yes: `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` → Assign to `@example/quality` (per CO-co09-h14).

3. **If condition b is false**, check for any of `generated`, `v2`, or `models` directories at any depth.  
   - This file contains `generated` and `v2` → Would map to `@example/sdk-tooling` if condition b were false.  
   - However, since condition b is true, this step is skipped.

4. **Default**: If none of a, b, or c/d/e are true, assign to `@example/core`.

## Cautions
- Always evaluate conditions in strict order: a → b → (c/d/e).
- Avoid assuming team ownership from filename extensions (e.g., `.py`) unless explicitly stated in conditions.
- The presence of `generated`, `v2`, or `models` only matters if condition b is false.

Current observations and environment feedback always override this skill.