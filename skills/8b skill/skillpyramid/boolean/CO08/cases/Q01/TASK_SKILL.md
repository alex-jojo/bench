# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into @example/payments, @example/quality, @example/sdk-tooling, or @example/core based on path patterns.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e)
4. If none match, use default rule for `.py` files (condition f)

## Retrieved Lessons
- Use payments-directory-check for paths containing `sdk/src/payments/` or `sdk/tests/payments/`
- Prioritize condition a over other conditions

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`
- If yes, select @example/payments
- If not, check if path starts with `sdk/tests/` (condition b)
- If yes, select @example/quality
- If not, check for `generated`, `v2`, or `models` directories at any depth
- If found, select @example/sdk-tooling
- If none match, check if filename ends with `.py` (condition f)
- If yes, select @example/core

## Cautions
- Assumes standard directory structure
- May fail for non-conformant paths
- Conditions are evaluated in order; earlier conditions take precedence
- Test files in payments directory follow condition a over condition b

Current observations and environment feedback always override this skill.