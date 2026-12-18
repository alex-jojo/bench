# Promotion Selector by Sequential Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating ordered conditions based on order details and applying the first true condition.

## Possible Strategies
1. Check if store-brand item (e) and subtotal ≥ CNY 200 (d) are true → apply "CNY 20 off"
2. If not, check weekend order (f) → apply "Free shipping"
3. If not, check first order (a) and membership (b) → apply "Double points"
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- Use "CNY 20 off" when store-brand item (e) and subtotal ≥ CNY 200 (d) are true
- Weekend orders (f) take precedence over other conditions
- First-time members (a and b) qualify for "Double points"
- Default to "No promotion" when none of the conditions are met

## Execution Checklist
- Verify order contains store-brand item (e) and subtotal ≥ CNY 200 (d)
- Confirm order was not placed on weekend (f)
- Check if customer is first-time (a) and member (b)
- If all conditions fail, select "No promotion" as default

## Cautions
- Conditions must be evaluated in the specified order
- Ensure accurate parsing of order details
- "CNY 20 off" takes priority over other promotions
- Default applies only when all conditions are false

Current observations and environment feedback always override this skill.