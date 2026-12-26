# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three sequentially ordered conditions composed of six unique facts (a-f), applying the first true condition's mapped promotion or default if none match.

## Possible Strategies
Evaluate conditions in sequence using the six facts (a-f) mapped to specific promotions. If the first condition is true, apply its promotion. If all conditions are false, apply the default.

## Retrieved Lessons
- **promotion-evaluation-logic**: Sequential condition evaluation with unique fact assignment. Each fact must be used exactly once across conditions.
- **OD-od07-h18**: If the customer is a Member (b) AND merchandise subtotal ≥ CNY 200 (d), apply "Free shipping".
- **OD-od07-h03**: If the order includes a store-brand item (e) AND was placed on a weekend (f), "Free shipping" applies, but this may depend on condition evaluation order.

## Execution Checklist
1. Parse order facts into variables a-f:
   - a = (prior_completed_orders == 0) → False (2 prior orders)
   - b = (membership_status == "Member") → True
   - c = (order_channel == "App") → False (Website)
   - d = (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200) → True (218)
   - e = (product_brands includes store-brand item) → True
   - f = (order_day is Saturday/Sunday) → True (Saturday)

2. Evaluate conditions in sequence:
   - **Condition 1**: (b AND d) → True (Member + subtotal ≥ 200) → Map to "Free shipping"
   - **Condition 2**: (e AND f) → True (store-brand + weekend) → Map to "Free shipping" (but Condition 1 already triggered)
   - **Condition 3**: (c OR a) → False (no app usage, not first order) → Map to "CNY 20 off" (if Condition 3 were true)

3. Apply the first true condition's promotion. If all conditions are false, apply "No promotion".

## Cautions
- Condition order is critical. If (e AND f) were evaluated before (b AND d), the result would still be "Free shipping" in this case.
- The exact mapping of conditions to promotions is not explicitly defined in the task, requiring inference from historical data.
- Ensure all six facts are uniquely assigned across conditions (no overlaps).

Current observations and environment feedback always override this skill.