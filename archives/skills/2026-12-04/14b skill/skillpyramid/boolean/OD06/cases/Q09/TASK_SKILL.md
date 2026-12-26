# Evaluate Checkout Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the correct promotion label for an order based on six facts (a-f) and three ordered conditions, using a shared condition evaluation framework

## Possible Strategies
Use the shared condition evaluation framework to check three ordered conditions in priority order, with the first true condition determining the promotion label. If no conditions are met, apply the default "No promotion".

## Retrieved Lessons
- **OD-od06-h12**: Free shipping applies when merchandise subtotal ≥ CNY 200 **and** the order includes a store-brand item (d AND e)
- **free-shipping-for-app-store-brand**: Free shipping applies when order is placed via app **and** includes store-brand item (c AND e)
- **od-od06-h16**: Free shipping applies when order includes store-brand item **and** is placed on weekend (e AND f)

## Execution Checklist
1. Evaluate the six facts for the order:
   - a: First order (prior_completed_orders = 0)
   - b: Membership status is "Member" (false for "Regular customer")
   - c: Order placed through app
   - d: Merchandise subtotal ≥ CNY 200
   - e: Order includes store-brand item
   - f: Order placed on Saturday/Sunday

2. Check conditions in priority order:
   - **Condition 1**: c AND e (App + store-brand item) → "Free shipping"
   - **Condition 2**: e AND f (Store-brand item + weekend) → "Free shipping"
   - **Condition 3**: b AND d AND e (Member + subtotal ≥ 200 + store-brand) → "CNY 20 off"

3. If none of the conditions are true, apply the default "No promotion"

## Cautions
- Conditions must be evaluated in strict priority order (Condition 1 > Condition 2 > Condition 3)
- Membership status "Regular customer" explicitly negates "Member" status (b = false)
- Subtotal < CNY 200 (d = false) disqualifies conditions requiring d
- If a condition uses a fact (e.g., e) in multiple conditions, it violates the task structure's rule that each fact occurs exactly once across the three conditions

Current observations and environment feedback always override this skill.