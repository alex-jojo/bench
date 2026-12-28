# Determine File Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the conditions in order (a, b, c, d, e) and apply the first true condition. If none are true, use the default.

## Retrieved Lessons
- **CO-co12-h15**: The path `sdk/src/payments/v2/custom/models/refund.ts` satisfies condition a but was correctly labeled as `@example/quality`, indicating potential rule ambiguity.
- **CO-co12-h09**: The path `sdk/tests/payments/v2/generated/models/refund.test.ts` satisfies condition a and is correctly labeled as `@example/payments`.
- **CO-co12-h19**: The path `sdk/src/orders/v2/generated/models/dispatch.ts` satisfies condition c and is correctly labeled as `@example/core`.

## Execution Checklist
1. **Check Condition a**: The directory immediately after `sdk/src/` is `payments`.  
   - Path: `sdk/src/payments/v2/generated/models/refund.ts` → **True** (directory is `payments`).  
   - **Team**: `@example/payments`.

2. **Check Condition b**: The path starts with `sdk/tests/`.  
   - Path: `sdk/src/payments/...` → **False**.

3. **Check Condition c**: A directory component is exactly `generated`.  
   - Path: `sdk/src/payments/v2/generated/...` → **True** (directory `generated` exists).  
   - **Team**: `@example/core` (if condition c is prioritized, but condition a is checked first).

4. **Check Condition d**: A directory component is exactly `v2`.  
   - Path: `sdk/src/payments/v2/...` → **True** (directory `v2` exists).  
   - **Team**: `@example/core` (if condition d is prioritized, but condition a is checked first).

5. **Check Condition e**: A directory component is exactly `models`.  
   - Path: `sdk/src/payments/v2/generated/models/...` → **True** (directory `models` exists).  
   - **Team**: `@example/core` (if condition e is prioritized, but condition a is checked first).

6. **Default**: Use `@example/core` if none of the conditions are met.

## Cautions
- Conditions are evaluated in order (a → b → c → d → e).  
- If condition a is true, it takes precedence over other conditions.  
- Ambiguities in the rules (e.g., conflicting examples) may require reevaluation of the conditions.  
- Ensure the path meets the criteria for each condition as described.  
- Current observations and environment feedback always override this skill.