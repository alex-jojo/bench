# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes.

## Possible Strategies
1. **Check first order status (a):** If the customer has zero prior orders, apply "Double points".
2. **Check subtotal threshold (d):** If the merchandise subtotal is at least CNY 200, apply "CNY 20 off".
3. **Check weekend placement (f):** If the order was placed on Saturday or Sunday, apply "Free shipping".
4. **Default:** If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od12-h18:** App orders with a subtotal ≥ CNY 200 trigger "CNY 20 off".
- **OD-od12-h07:** Membership status (b) is evaluated first, but this case does not meet it.
- **OD-od12-h19:** "Double points" applies when membership (b) and app (c) are true, but this case does not meet those.

## Execution Checklist
- **Check first order status (a):** If `prior_completed_orders = 0`, apply "Double points".
- **Check subtotal threshold (d):** If `merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200`, apply "CNY 20 off".
- **Check weekend placement (f):** If `order_day` is Saturday or Sunday, apply "Free shipping".
- **Default:** If none of the above, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order: a → d → f.
- Membership status (b) and app usage (c) are not part of the conditions in this case.
- Subtotal (d) is only considered if earlier conditions (a) are false.
- The default "No promotion" applies only when all three conditions are false.