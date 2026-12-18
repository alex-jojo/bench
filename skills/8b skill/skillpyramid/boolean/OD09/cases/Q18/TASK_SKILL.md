# Promotion Selector by Condition Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the applicable promotion by evaluating ordered conditions against order facts and selecting the first matching promotion. If no conditions match, defaults to "No promotion".

## Possible Strategies
1. Evaluate the three ordered conditions (a, c, e) in sequence using the condition-order-evaluator.
2. If any condition is met, apply the corresponding promotion based on priority.
3. If all conditions are unmet, default to "No promotion".

## Retrieved Lessons
- **od-od09-h06**: Uses app (c) and store-brand (e) conditions for "Double points".
- **od-od09-h13**: Prioritizes store-brand (e) or weekend (f) for "CNY 20 off".
- **od09-h08**: Applies "CNY 20 off" when subtotal meets CNY 200 threshold (d).

## Execution Checklist
1. **Check if the order is placed through the app (c)**: True in this case.
2. **Check if the order includes a store-brand item (e)**: True in this case.
3. **Check if the subtotal meets CNY 200 threshold (d)**: False (subtotal is 86 CNY).
4. **Evaluate conditions in order**: The first true condition is app (c), which maps to "Double points".
5. **Default to "No promotion" if all conditions are unmet**: Not applicable here.

## Cautions
- Conditions must be evaluated in strict order. Default applies only if all three conditions are unmet.
- Ensure correct mapping between conditions and promotion labels. "Double points" is applied if app (c) or store-brand (e) is true and prioritized.
- The promotion "CNY 20 off" requires either a subtotal ≥200 (d) or weekend (f), which are not met here.

Current observations and environment feedback always override this skill.