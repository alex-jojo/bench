# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three conditions in sequence to determine the applicable promotion. The first true condition determines the promotion; if none are true, apply the default "No promotion".

## Possible Strategies
1. **Check condition 1 (Saturday/Sunday)**: If true, apply "Free shipping".
2. **Check condition 2 (Membership + Subtotal ≥ CNY 200)**: If true, apply "Double points".
3. **Check condition 3 (Store-brand item)**: If true, apply "CNY 20 off".
4. **Default**: If none of the conditions are true, apply "No promotion".

## Retrieved Lessons
- **OD-od06-h16**: If the order is placed on Saturday (f), apply "Free shipping".
- **OD-od06-h05**: If the customer is a member (b) and subtotal ≥ CNY 200 (d), apply "Double points".
- **OD-od06-h03**: If the first order (a) and subtotal (d) are true, apply "Free shipping".
- **OD-od06-h01**: If all three conditions are false, apply the default "No promotion".

## Execution Checklist
1. **Check condition 1 (Saturday/Sunday)**:
   - Fact: `order_day` is "Saturday" (true).
   - **Action**: Apply "Free shipping".
   - **Verification**: If this condition is true, no further checks are needed.

2. **Check condition 2 (Membership + Subtotal ≥ CNY 200)**:
   - Fact: `membership_status` is "Member" (true), but `merchandise_subtotal_cny_before_discounts_excluding_shipping` is 86 (false).
   - **Action**: Skip this condition (false).

3. **Check condition 3 (Store-brand item)**:
   - Fact: `product_brands` is "Includes a store-brand item" (true).
   - **Action**: Skip this condition (condition 1 already triggered).

## Cautions
- **Condition Order**: Always evaluate conditions in the specified sequence. Even if a later condition is true, it will not override an earlier one.
- **Fact Usage**: Ensure each of the six facts (a, b, c, d, e, f) is used exactly once across the three conditions.
- **Default**: Only apply "No promotion" if all three conditions are false.
- **Feedback**: Correct feedback confirms the submitted label, while incorrect feedback rules it out. The correct label remains unknown until verified.

Current observations and environment feedback always override this skill.