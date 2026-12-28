# Promotion Chooser Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on order attributes, prioritizing first-order app promotions, then subtotal and store-brand item criteria, and finally day-of-week and subtotal criteria. Use the first matching condition or default to "No promotion".

## Possible Strategies
1. Check if the order is a first order (a) and placed via app (c). If true, apply "Double points".
2. If not, check if the order includes a store-brand item (e) and has a subtotal ≥ CNY 200 (d). If true, apply "CNY 20 off".
3. If not, check if the order was placed on Saturday/Sunday (f). If true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h08**: Apply "Double points" for Member status (b) and store-brand item (e).
- **OD-od01-h17**: Apply "CNY 20 off" when subtotal ≥ CNY 200 (d) and store-brand item (e) are true.
- **OD-od01-h18**: Apply "Free shipping" for Saturday/Sunday (f) orders, with priority over other promotions.

## Execution Checklist
- **Check a (first order)**: True (prior_completed_orders = 0).
- **Check c (app usage)**: False (order_channel = "Website").
- **Check d (subtotal ≥ CNY 200)**: True (218 CNY).
- **Check e (store-brand item)**: True (product_brands = "Includes a store-brand item").
- **Check f (Saturday/Sunday)**: False (order_day = "Wednesday").

**Decision Flow**:
1. a and c: False (c is false).
2. d and e: True (both are true) → Apply **"CNY 20 off"**.
3. f: False.

## Cautions
- Ensure conditions are evaluated in strict order. Prioritize first-order app promotions over other criteria.
- Verify subtotal and day-of-week checks only when higher-priority conditions fail.
- The default "No promotion" applies only when none of the conditions are met.
- The order's first-order status (a) overrides other conditions if applicable.