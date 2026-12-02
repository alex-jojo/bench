# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path conditions and CODEOWNERS policy, prioritizing payments directory checks before evaluating other conditions.

## Possible Strategies
1. Check if path matches payments directory condition (a)
2. If not, check if path starts with sdk/tests/ (b)
3. If not, evaluate generated/v2/models directories (c/d/e)
4. Default to .py files (f)

## Retrieved Lessons
- Payments directory paths (sdk/src/payments/ or sdk/tests/payments/) always map to @example/payments
- Test paths in payments directory follow payments ownership
- Non-payments test paths default to @example/quality
- .py files default to @example/core unless other conditions apply

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
  - If yes → return @example/payments
- If condition a not met, check if path starts with sdk/tests/ (condition b)
  - If yes → return @example/quality
- If neither a nor b apply, check for generated/v2/models directories (conditions c/d/e)
  - If any found → evaluate based on specific rules
- If all above fail, check if filename ends with .py (condition f)
  - If yes → return @example/core

## Cautions
- Conditions must be evaluated in strict priority order
- Test paths in payments directory follow payments ownership
- .py files default to core team unless other conditions apply
- Never override payments directory condition (a) with other conditions

Current observations and environment feedback always override this skill.