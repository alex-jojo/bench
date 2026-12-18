# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify SDK file ownership into one of four teams: payments, quality, sdk-tooling, or core based on path structure and filename patterns.

## Possible Strategies
1. Check if the path matches condition a (payments directory in sdk/src or sdk/tests)
2. If not, check if the path starts with sdk/tests/
3. If not, check for presence of generated/v2/models directories at any depth
4. Default to quality if no conditions match

## Retrieved Lessons
- sdk-team-ownership-rules: Uses directory structure and filename patterns to determine ownership with strict condition ordering
- Condition a takes precedence over condition b even if both are technically true
- Generated/v2/models directories at any depth trigger sdk-tooling ownership
- Filename extensions do not influence ownership decisions

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ → if yes, select @example/payments
- If not, check if path starts with sdk/tests/ → if yes, select @example/quality
- If not, check for any directory components matching generated/v2/models → if found, select @example/sdk-tooling
- If none of the above, select @example/quality by default

## Cautions
- Conditions must be evaluated in strict order: payments directory > tests prefix > tooling directories > default
- Nested directories must be evaluated for all conditions
- Filename rules only apply when no directory conditions match
- The presence of .py files does not override directory-based ownership rules

Current observations and environment feedback always override this skill.