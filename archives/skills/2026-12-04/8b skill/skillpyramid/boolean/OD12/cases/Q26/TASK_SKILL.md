# Promotion Selection with Conditional Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three prioritized conditions in sequence using order attributes (membership, order channel, subtotal, store-brand items, order day, and first-order status). Apply the first true condition's promotion; use the default if none are met.

## Possible Strategies
1. **Check Membership Status (b)**: If the customer is a "Member", apply the corresponding promotion.
2. **Verify App Placement (c) and Subtotal (d)**: If the order was placed via the app and subtotal ≥ CNY 200, apply "CNY 20 off".
3. **Assess Store-Brand Items (e) and Weekend Orders (f)**: If the order includes store-brand items or was placed on a weekend, evaluate for "Double points" or "Free shipping".
4. **Default to "No promotion"**: If all conditions are false.

## Retrieved Lessons
- **Condition-evaluation-cny20off**: Prioritizes `b` > `c` > `d` for "CNY 20 off".
- **OD-od12-h08**: Uses `a ∧ b` for "Double points".
- **OD-od12-h10**: Evaluates `e ∧ f` for store-brand/weekend promotions.

## Execution Checklist
1. **Check Membership Status (b)**: 
   - If `membership_status == "Member"`, apply "Double points" (from OD-od12-h08).
   - If `membership_status == "Regular customer"`, proceed to next condition.
2. **Verify App Placement (c) and Subtotal (d)**:
   - If `order_channel == "App"` **and** `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200`, apply "CNY 20 off".
3. **Assess Store-Brand Items (e) and Weekend Orders (f)**:
   - If `product_brands == "Includes a store-brand item"` **and** `order_day == "Saturday/Sunday"`, apply "Free shipping".
4. **Default**: If all conditions fail, return "No promotion".

## Cautions
- **Condition Order**: Strictly evaluate `b` > `c` > `d` > `e` > `f`.
- **Membership Status**: "Regular customer" is not eligible for "Double points".
- **Weekend Orders**: Only apply if `order_day` is Saturday or Sunday.
- **Subtotal**: Must exclude shipping and be ≥ CNY 200 for "CNY 20 off".
- **Store-Brand Items**: Only evaluate if all prior conditions are false.

Current observations and environment feedback always override this skill.