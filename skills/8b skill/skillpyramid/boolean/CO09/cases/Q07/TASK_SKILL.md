# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in the SDK repository using prioritized directory and filename rules.

## Possible Strategies
1. Check if path matches payments directory rule (a)
2. Verify if path starts with sdk/tests (b)
3. Detect presence of generated/v2/models directories (c/d/e)
4. Default to core if none apply (f)

## Retrieved Lessons
- Prioritize directory hierarchy over filename patterns
- Evaluate conditions sequentially: a > b > (c/d/e) > f
- Paths under sdk/tests/payments/ always map to @example/payments
- .py files default to @example/core only if no other conditions apply

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
- If not, check if path starts with sdk/tests/ but not payments/ (condition b)
- If not, check for any directory component being generated/v2/models at any depth (conditions c/d/e)
- If none match, check if filename ends with .py (condition f)
- Default to @example/core if all conditions fail

## Cautions
- Conditions must be evaluated in strict order
- Filename patterns only apply when all prior conditions fail
- Paths under sdk/tests/payments/ always map to @example/payments regardless of deeper directories

Current observations and environment feedback always override this skill.