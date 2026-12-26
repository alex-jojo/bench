# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on condition evaluation order and order data.

## Possible Strategies
Evaluate conditions in the order d > e > f > a > b > c. Apply the first true condition's corresponding promotion. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **od-od02-h09**: "Double points" requires app channel (c) and subtotal ≥ CNY 200 (d) to be true.
- **od-od02-h12**: "Free shipping" applies when the first true condition is f (weekend order).
- **od-od02-h07**: Promotion selection depends on condition evaluation order, with e (store-brand item) mapping to "Free shipping".

## Execution Checklist
1. **Check d (subtotal ≥ CNY 200)**: Current subtotal is 86 (false).
2. **Check e (store-brand item)**: True (product_brands includes store-brand item).
3. **Map e to promotion**: "Free shipping" is applied when e is the first true condition.
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Assumes condition evaluation order matches shared logic (d > e > f > a > b > c).
- "Free shipping" is explicitly mapped to e in retrieved skills.
- Requires accurate mapping of conditions to promotions as defined in shared logic.

Current observations and environment feedback always override this skill.