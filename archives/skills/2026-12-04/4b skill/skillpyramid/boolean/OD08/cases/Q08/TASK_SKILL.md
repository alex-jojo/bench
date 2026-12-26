# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on the order's attributes and the store's promotion rules.

## Possible Strategies
1. Check if the order meets any of the three priority conditions in sequence:
   - **Condition 1**: First order (a) and order placed through the app (c) → "First-order+app" condition.
   - **Condition 2**: Membership status is "Member" (b) and subtotal ≥ CNY 200 (d) → "Member+subtotal" condition.
   - **Condition 3**: Order includes a store-brand item (e) and subtotal ≥ CNY 200 (d) → "Store-brand+subtotal" condition.
2. If none of the three conditions are met, apply the default promotion ("No promotion").

## Retrieved Lessons
- **apply-double-points-based-on-conditions**: Prioritizes "Double points" if any of the three conditions (store-brand item, member+subtotal, first-order+app) are met in order.
- **OD-od08-h03**: Applies "Free shipping" if the subtotal is ≥ CNY 200 after checking "Double points" conditions.
- **OD-od08-h05**: Applies "CNY 20 off" if the order was placed via the app (c) is true, with reuse of "Double points" logic for condition evaluation.

## Execution Checklist
1. **Check if the order is a first order (a)**:
   - If true and order was placed through the app (c), apply "Double points".
   - If false, proceed to next condition.
2. **Check if the customer is a member (b) and subtotal ≥ CNY 200 (d)**:
   - If true, apply "Double points".
   - If false, proceed to next condition.
3. **Check if the order includes a store-brand item (e) and subtotal ≥ CNY 200 (d)**:
   - If true, apply "Double points".
   - If false, proceed to default.
4. **If none of the above conditions are met**, apply "No promotion".

## Cautions
- Ensure the order attributes are correctly interpreted (e.g., "Third-party brands only" means e is false).
- The order day (Wednesday) does not affect the promotion in this case.
- The promotion logic must prioritize the first true condition in the sequence.
- Always verify the order's subtotal and product brands to determine if store-brand item (e) is included.