# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path conditions in priority order to select the correct team from [@example/payments, @example/quality, @example/sdk-tooling, @example/core].

## Possible Strategies
1. **Check for 'payments' directory (condition a)**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to @example/payments.
2. **Check for 'sdk/tests/' prefix (condition b)**: If the path starts with `sdk/tests/`, assign to @example/quality.
3. **Check for 'generated', 'v2', or 'models' directories (conditions c/d/e)**: If any of these directories exist at any depth, assign to @example/core.
4. **Default to filename (condition f)**: If no other conditions match and the filename ends with `.py`, assign to @example/sdk-tooling.

## Retrieved Lessons
- **CO-co07-h02/h06/h14**: Paths starting with `sdk/tests/` consistently map to @example/quality. This is validated by multiple observations where such paths were correctly labeled as quality, even when containing `v2` or `models` directories.
- **CO-co07-h20**: Paths starting with `sdk/tests/` and containing `v2`, `models`, or `generated` directories map to @example/core. However, this rule is secondary to condition b, which takes priority.
- **CO-co07-h10**: Paths starting with `sdk/tests/payments/` (condition a) override other conditions and map to @example/payments.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If **yes**, label as `@example/payments` and complete.
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If **yes**, label as `@example/quality` and complete.
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
   - If **yes**, label as `@example/core` and complete.
4. **Check condition f**: Does the filename end with `.py`?  
   - If **yes**, label as `@example/sdk-tooling` and complete.

## Cautions
- **Condition priority**: Condition b (`sdk/tests/`) overrides all other conditions, including c/d/e.  
- **Ambiguity in overlapping conditions**: If a path meets multiple conditions (e.g., `sdk/tests/v2/...`), condition b takes precedence.  
- **Filename fallback**: Only use condition f if no other conditions match.  

Current observations and environment feedback always override this skill.