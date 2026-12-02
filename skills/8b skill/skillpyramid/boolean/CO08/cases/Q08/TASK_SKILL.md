# File Team Ownership Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into @example/payments, @example/quality, @example/sdk-tooling, or @example/core based on path patterns

## Possible Strategies
1. Check if path contains 'payments' directory immediately after sdk/src/ or sdk/tests/ (condition a)
2. Verify if path starts with sdk/tests/ (condition b)
3. Detect presence of generated/v2/models directories at any depth (conditions c/d/e)
4. Check filename extension (condition f)

## Retrieved Lessons
- payments-directory-check: Use 'payments' directory presence as primary ownership indicator when path starts with sdk/src/payments/ or sdk/tests/payments/

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
- If true, select @example/payments
- If false, check if path starts with sdk/tests/ (condition b)
- If true, select @example/quality
- If false, check for generated/v2/models directories at any depth (conditions c/d/e)
- If any of c/d/e are true, select @example/sdk-tooling
- If none of the above, select @example/core

## Cautions
- Conditions must be evaluated in strict order
- Filename extensions (e.g. .ts) are irrelevant
- Generated/v2/models directories only override if conditions a/b are false
- Always verify against the full path, not just filename

Current observations and environment feedback always override this skill.