# Promotion-Condition-Sequential-Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on sequential condition evaluation of order details, defaulting to "No promotion" if none of the conditions are met.

## Possible Strategies
Evaluate the three conditions in order: 
1. Check if (a) first order AND (b) member → "Double points"
2. Check if (c) app AND (d) subtotal ≥ 200 → "Free shipping"
3. Check if (e) store-brand item AND (f) weekend → "CNY 20 off"

## Retrieved Lessons
- **OD-od08-h08**: "Double points" for member status (b)
- **OD-od08-h03**: "Free shipping" for subtotal ≥ 200 and not via app (c)
- **OD-od08-h07**: "Free shipping" for weekend orders (f)

## Execution Checklist
1. **Check Condition 1**: 
   - a = true (first order)
   - b = false (not a member)
   - Result: Condition 1 is false → "Double points" not applied.

2. **Check Condition 2**: 
   - c = true (app)
   - d = false (subtotal < 200)
   - Result: Condition 2 is false → "Free shipping" not applied.

3. **Check Condition 3**: 
   - e = true (store-brand item)
   - f = false (not weekend)
   - Result: Condition 3 is false → "CNY 20 off" not applied.

4. **Default**: All conditions are false → Apply "No promotion".

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.
- Environment feedback always overrides pre-defined logic.
- Verify that the order details match the conditions exactly as described.