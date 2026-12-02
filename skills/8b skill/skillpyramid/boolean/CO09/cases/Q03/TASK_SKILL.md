# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path patterns using priority conditions and CODEOWNERS policy

## Possible Strategies
1. Check if path matches payments directory pattern (sdk/src/payments/ or sdk/tests/payments/)
2. If not, check for sdk/tests/ prefix
3. Evaluate generated/v2/models directories if needed
4. Use filename extension as fallback

## Retrieved Lessons
- Payments directory check (a) takes priority over test path checks (b)
- Generated/v2/models (c/d/e) are secondary conditions
- .py files (f) use separate rules but aren't applicable here
- Quality team (quality) handles non-payments test paths after payments check

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
- If true, return @example/payments
- If false, check if path starts with sdk/tests/ (condition b)
- If true, return @example/quality
- If neither, evaluate generated/v2/models directories (c/d/e)
- If none apply, check filename extension (f)

## Cautions
- Conditions must be evaluated in strict priority order
- Payments directory check (a) overrides all other conditions
- .ts files don't trigger .py-specific rules (f)
- Generated directories (c) are only evaluated if a/b are not met

Current observations and environment feedback always override this skill.