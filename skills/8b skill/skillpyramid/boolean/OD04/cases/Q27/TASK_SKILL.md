# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order conditions and thresholds, prioritizing the first true condition.

## Possible Strategies
Evaluate the three ordered conditions in sequence:
1. Check if the customer has no prior orders (a = true) and the order includes a store-brand item (e = true)
2. Verify if the merchandise subtotal meets the CNY 200 threshold (d = true)
3. Check membership status and order channel (b = true and c = true)

## Retrieved Lessons
- When a = true and e = true, apply "Double points" promotion even if subtotal < CNY 200
- Subtotal threshold (d) is a separate condition that triggers "Double points" if met
- Membership status (b) and order channel (c) combination triggers "Free shipping"

## Execution Checklist
1. Verify customer has no prior orders (a = true) and order includes store-brand item (e = true)
   - If both true, apply "Double points" promotion
2. If first condition fails, check if subtotal ≥ CNY 200 (d = true)
   - If true, apply "Double points" promotion
3. If both first and second conditions fail, check if membership status (b = true) and order through app (c = true)
   - If both true, apply "Free shipping" promotion
4. If all conditions fail, default to "No promotion"

## Cautions
- Subtotal threshold (d) must be explicitly checked even if first order/store-brand conditions are met
- Membership status (b) and order channel (c) are separate conditions that require both to be true for "Free shipping"
- Always verify the order day (f) is not Saturday/Sunday as it may affect promotions
- The promotion selection follows strict condition priority order
Current observations and environment feedback always override this skill.