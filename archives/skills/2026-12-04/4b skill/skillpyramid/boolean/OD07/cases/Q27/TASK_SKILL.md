# Promotion Selection Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order attributes and condition evaluation.

## Possible Strategies
Evaluate the three conditions in order: 
1. First order (a) and member status (b) → "Double points"
2. Store-brand item (e) and Saturday/Sunday (f) → "Free shipping"
3. App (c) or subtotal ≥ CNY 200 (d) → "CNY 20 off"
Default: "No promotion"

## Retrieved Lessons
- Conditions are evaluated in sequence, using the first true condition.
- Each fact (a–f) is used exactly once across the three conditions.
- "Double points" applies to first orders and members.
- "Free shipping" applies to store-brand items on weekends.
- "CNY 20 off" applies to app orders or high subtotals.

## Execution Checklist
1. **Check if a (first order) and b (member) are true**: 
   - a = true (prior_completed_orders = 0)
   - b = true (membership_status = "Member")
   - **Condition 1 is true → Apply "Double points"**.
2. If condition 1 is false, check condition 2 (e and f):
   - e = true (product_brands = "Includes a store-brand item")
   - f = false (order_day = "Wednesday")
   - **Condition 2 is false**.
3. If condition 2 is false, check condition 3 (c or d):
   - c = false (order_channel = "Website")
   - d = false (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86)
   - **Condition 3 is false**.
4. **Default to "No promotion"** if all conditions are false.

## Cautions
- Ensure conditions are evaluated in the correct order.
- Verify that all six facts (a–f) are used exactly once.
- If feedback contradicts expected outcomes, re-evaluate condition logic.
- Prioritize the first true condition in the sequence.