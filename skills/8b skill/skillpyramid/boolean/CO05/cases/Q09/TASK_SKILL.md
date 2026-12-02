# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path by evaluating it against prioritized conditions.

## Possible Strategies
1. Check if the path meets condition a (payments directory immediately after sdk/src/ or sdk/tests/).
2. If not, check condition b (path starts with sdk/tests/).
3. If neither, check for any occurrence of generated, v2, or models directories (conditions c/d/e).
4. If all fail, use the default team @example/core.

## Retrieved Lessons
- Paths under `sdk/tests/payments/` (condition a) consistently map to `@example/payments` (CO-co05-h04).
- Condition a takes precedence over condition b (CO-co05-h09).
- The presence of `generated`, `v2`, or `models` directories maps to `@example/core` (CO-co05-h18).
- Paths starting with `sdk/tests/` map to `@example/quality` unless overridden by condition a (CO-co05-h17).

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - For path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts`: Yes, the directory after `sdk/tests/` is `payments`.  
  - **Action**: Apply `@example/payments` (condition a takes precedence over condition b).

- **Verify no conflicting conditions**:  
  - Does the path contain `generated`, `v2`, or `models` directories?  
    - No, the path includes `v1` but not `generated`, `v2`, or `models`.  
  - **Action**: Skip conditions c/d/e.

- **Default fallback**:  
  - If all conditions fail, use default `@example/core`.  
  - **Action**: Not needed here, as condition a is satisfied.

## Cautions
- Ensure conditions are evaluated in order of priority (a > b > c/d/e).  
- Ambiguities may arise if multiple conditions are met; prioritize condition a over others.  
- The presence of `v1` does not trigger condition d (v2).  

Current observations and environment feedback always override this skill.