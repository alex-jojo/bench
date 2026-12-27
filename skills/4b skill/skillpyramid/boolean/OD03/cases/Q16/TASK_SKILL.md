# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order attributes, evaluating conditions in sequence and applying the first valid rule.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If not, check if the customer is a member (b) or placed through the app (c). If either is true, apply "CNY 20 off".
3. If not, check if the order meets (d and e) or is placed on Saturday/Sunday (f). If either is true, apply "Free shipping".
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **Double points**: Applied if the order is a first order (a).
- **CNY 20 off**: Applied if the customer is a member (b) or placed through the app (c).
- **Free shipping**: Applied if the order includes a store-brand item (e) and meets the subtotal threshold (d), or is placed on a weekend (f).
- **No promotion**: Default if none of the conditions are met.

## Execution Checklist
1. **Check first order status (a)**:
   - If `prior_completed_orders == 0`, apply "Double points".
   - Else, proceed to next condition.
2. **Check membership or app channel (b or c)**:
   - If `membership_status == "Member"` or `order_channel == "App"`, apply "CNY 20 off".
   - Else, proceed to next condition.
3. **Check store-brand item and subtotal (d and e) or weekend (f)**:
   - If `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` and `product_brands == "Store-brand"`, apply "Free shipping".
   - Else if `order_day == "Saturday"` or `order_day == "Sunday"`, apply "Free shipping".
   - Else, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in order. Fact reuse across conditions is mandatory per the task structure.
- The default "No promotion" applies only if none of the conditions are met.
- Feedback overrides the skill's logic; always verify with the current observation and environment feedback.