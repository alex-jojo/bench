# Code Owner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path based on directory structure and filename patterns according to the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the following conditions in order of precedence:
1. **Condition a**: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
2. **Condition b**: Check if the path starts with `sdk/tests/`.
3. **Condition c/d/e**: Check for directories named `generated`, `v2`, or `models` at any depth.
4. **Default**: Assign `@example/core` if none of the conditions apply.

## Retrieved Lessons
- **Condition b takes precedence** over other conditions (e.g., `models` in the path does not override `sdk/tests/`).
- **Condition e (models)** can override other conditions if `b` is false, but only if `b` is not met.
- **Condition c (generated)** maps to `@example/sdk-tooling`, while **condition e (models)** maps to `@example/core`.

## Execution Checklist
1. **Check condition a**: Does the path have `payments` immediately after `sdk/src/` or `sdk/tests/`?  
   - For `sdk/tests/orders/...`, the directory after `sdk/tests/` is `orders`, so **a is false**.
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Yes, the path is `sdk/tests/orders/...`, so **b is true**.  
   - Assign `@example/quality` as per condition b.
3. **Check conditions c/d/e** (only if b is false):  
   - Not applicable here since b is true.
4. **Default**: If none of the conditions apply, assign `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c/d/e). Later conditions cannot override earlier ones unless explicitly stated in the rules.
- The presence of `models` in the path (condition e) does not override condition b if b is true.
- Always prioritize the first matching condition in the ordered evaluation.