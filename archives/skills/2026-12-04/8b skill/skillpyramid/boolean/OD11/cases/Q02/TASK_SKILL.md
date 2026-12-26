# Promotion Evaluation Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in a prioritized order, applying the first true condition's mapped promotion, and using a default if none are met.

## Possible Strategies
1. Check if the order is placed via app (c) and includes store-brand item (e) first, as these conditions take priority.
2. If those are false, evaluate subtotal (d) and weekend (f) conditions.
3. If all prior conditions are false, check if it's a first order (a) or member status (b).
4. If none apply, default to "No promotion".

## Retrieved Lessons
- **od-od11-h18**: Prioritize app (c) + store-brand (e) for "Double points" over subtotal/day combinations.
- **od-od11-h13**: Use "No promotion" as default when key conditions unmet.
- **od-od11-h07**: Validate weekend (f) + store-brand (e) for "Free shipping", but ensure other conditions don't override.

## Execution Checklist
- **Check app (c) and store-brand (e)**: Both are true → apply "Double points".
- **Verify subtotal (d) and weekend (f)**: Subtotal is 86 (false), weekday (false) → skip.
- **Check first order (a) or member (b)**: Prior orders = 2 (false), membership = "Regular customer" (false) → skip.
- **Default**: All conditions false → "No promotion" (but overridden by earlier true condition).

## Cautions
- Conditions must be evaluated in exact priority order: c+e > d+f > a/b.
- Ensure all facts are correctly mapped to conditions.
- Subtotal/day conditions are secondary to app/store-brand combinations.
- Membership status "Regular customer" makes b false.

Current observations and environment feedback always override this skill.