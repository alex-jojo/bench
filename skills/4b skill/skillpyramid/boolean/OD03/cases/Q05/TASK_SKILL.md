# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order characteristics.

## Possible Strategies
1. Check if the order is a first order (a = true) → "Double points"
2. Check if the customer is a member (b = true) or placed via app (c = true) → "CNY 20 off"
3. Check if the subtotal meets threshold (d = true) and includes store-brand item (e = true) or order is on Saturday (f = true) → "Free shipping"
4. Default to "No promotion" if none of the above apply

## Retrieved Lessons
- If d (subtotal ≥ 200) and e (store-brand item) are true → "Free shipping"
- If a (first order) is true → "Double points"
- If f (Saturday) is true and previous conditions fail → "Free shipping"

## Execution Checklist
- Check if a (prior_completed_orders = 0) → Double points
- Check if b (membership_status = "Member") → CNY 20 off
- Check if c (order_channel = "App") or (d and e) or f (order_day = "Saturday") → Free shipping
- If none apply → No promotion

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.
- Verify subtotal (d) and order day (f) thresholds.
- Correct feedback confirms the label; incorrect feedback rules out the submitted label.