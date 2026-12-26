# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into [@example/payments, @example/quality, @example/sdk-tooling, @example/core] based on path patterns

## Possible Strategies
1. Check if path contains 'payments' directory immediately after sdk/src or sdk/tests (condition a)
2. Verify if path starts with sdk/tests/ (condition b)
3. Detect presence of generated/v2/models directories at any depth (conditions c/d/e)
4. Default to .py file ownership (condition f) if none match

## Retrieved Lessons
- payments-directory-check: Use directory structure analysis to identify payments module ownership when paths start with sdk/src/payments/ or sdk/tests/payments/

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
- If false, check if path starts with sdk/tests/ (condition b)
- If false, check for generated/v2/models directories at any depth (conditions c/d/e)
- If none match, apply default to .py files (condition f) → @example/core

## Cautions
- Assumes directory structure follows documented patterns
- May fail if paths use non-standard naming
- Conditions must be evaluated in order; no overrides between a-c-e
- Default (@example/core) applies only when all conditions are false

Current observations and environment feedback always override this skill.