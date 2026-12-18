# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against ordered conditions mapping to team ownership rules.

## Possible Strategies
1. Parse the file path into directory components
2. Check conditions in order: 
   - Condition a: Path starts with `sdk/src/payments/` or `sdk/tests/payments/`
   - Condition b: Path starts with `sdk/tests/`
   - Conditions c/d/e: Any directory component is `generated`, `v2`, or `models`
   - Default: Assign to `@example/core` if none match
3. Map the first true condition to the corresponding team

## Retrieved Lessons
- Use directory structure prioritization over filename patterns
- Evaluate conditions in strict order with no skips
- The presence of `.py` files doesn't override directory-based ownership

## Execution Checklist
- Verify path starts with `sdk/src/payments/` → Assign to @example/payments
- Check for `sdk/tests/` prefix → Assign to @example/quality
- Scan all directories for `generated`, `v2`, or `models` → Assign to @example/sdk-tooling
- Default to @example/core if no conditions apply

## Cautions
- Never skip condition order even if a later condition seems likely
- Ensure path splitting correctly handles all directory separators
- Don't apply filename patterns (like .py) as primary determinants

Current observations and environment feedback always override this skill.