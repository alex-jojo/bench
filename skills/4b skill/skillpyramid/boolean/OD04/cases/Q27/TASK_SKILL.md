# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If a is false, check if the customer is a member (b). If true, apply "Double points".
3. If a and b are false, check if the order includes a store-brand item (e). If true, apply "Free shipping".
4. If none apply, default to "No promotion".

## Retrieved Lessons
- First-order and membership status (a/b) prioritize "Double points" when both are true.
- Store-brand item (e) with weekend (f) triggers "Free shipping" (though weekend is false here).
- Conditions must be evaluated in strict order, not in parallel.

## Execution Checklist
1. Check if `prior_completed_orders` is 0 (a is true):
   - If true, select "Double points".
   - If false, proceed to next check.
2. Check if `membership_status` is "Member" (b is true):
   - If true, select "Double points".
   - If false, proceed to next check.
3. Check if `product_brands` includes "store-brand item" (e is true):
   - If true, select "Free shipping".
   - If false, default to "No promotion".

## Cautions
- Conditions must be evaluated in the exact order (a → b → e).
- Ensure no condition is skipped or reordered.
- Weekend (f) and subtotal (d) are irrelevant for this instance.
- Feedback overrides all logic; adapt to current observation.