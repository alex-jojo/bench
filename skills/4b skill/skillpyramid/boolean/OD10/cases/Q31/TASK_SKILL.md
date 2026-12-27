# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the order's conditions to determine the applicable promotion from the given options.

## Possible Strategies
1. Check if the customer is a first-order buyer (a = true). If true, apply "Double points".
2. If not, check if the customer is a member (b = true) and the subtotal is at least CNY 200 (d = true). If both are true, apply "CNY 20 off".
3. If not, check if the order was placed via the app (c = true) and on Saturday or Sunday (f = true). If both are true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- Use sequential condition evaluation to determine the first applicable promotion.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.

## Execution Checklist
- **Check a (first order):** If true, apply "Double points".
- **Check b (member) and d (subtotal ≥ CNY 200):** If both true, apply "CNY 20 off".
- **Check c (app) and f (Saturday/Sunday):** If both true, apply "Free shipping".
- **Default:** If none of the above, apply "No promotion".

## Cautions
- Ensure all six facts are used exactly once in the three conditions.
- The order's day (f) and subtotal (d) are critical for conditions 2 and 3.
- Always verify the order's facts against the current observation before applying a promotion.
Current observations and environment feedback always override this skill.