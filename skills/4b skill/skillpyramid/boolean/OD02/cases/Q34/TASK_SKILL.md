# Promotion Selection Order Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on the order's attributes by evaluating three ordered conditions in sequence.

## Possible Strategies
Evaluate the three conditions in the specified order. The first true condition determines the promotion. If none are true, use the default. Conditions are combinations of the six facts (a-f), each used once.

## Retrieved Lessons
- **OD-od02-h05**: If the merchandise subtotal is at least CNY 200 (d), apply "CNY 20 off".
- **OD-od02-h02**: If the order is placed on Saturday/Sunday (f), apply "Free shipping".
- **OD-od02-h13**: If the order is a first order (a), apply "Double points".

## Execution Checklist
1. **Check Condition a (First Order)**: 
   - Fact: `prior_completed_orders` = 2 → **False**.
2. **Check Condition d (Subtotal ≥ 200)**: 
   - Fact: `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 218 → **True**.
   - Apply "CNY 20 off".
3. **Check Condition f (Saturday/Sunday)**: 
   - Fact: `order_day` = Wednesday → **False**.

## Cautions
- Ensure conditions are evaluated in the correct order (a → d → f).
- Verify that each condition uses a unique fact from a-f.
- If the order day is Saturday/Sunday, "Free shipping" applies, but this case does not reach that condition.
- The default "No promotion" applies only if all three conditions are false.