# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which promotion (Double points, CNY 20 off, Free shipping, or No promotion) applies based on order metadata using predefined conditions.

## Possible Strategies
Evaluate three prioritized conditions using order facts (a-f). Apply the first true condition. If none are true, use the default "No promotion".

## Retrieved Lessons
- **promotion-application-logic**: Conditions are evaluated in priority order, with the first true condition determining the promotion. Each of the six facts (a-f) must be used exactly once across the three conditions.
- **OD-od03-h20**: When an order has a subtotal ≥ CNY 200 (d) and includes a store-brand item (e), the promotion is "CNY 20 off". This overrides other conditions like weekend placement (f) if evaluated later.

## Execution Checklist
1. **Parse order metadata**:
   - a = prior_completed_orders == 0 → false (2 orders)
   - b = membership_status == "Member" → false ("Regular customer")
   - c = order_channel == "App" → true
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 → true (218)
   - e = product_brands includes store-brand → true
   - f = order_day is Saturday/Sunday → true (Saturday)

2. **Evaluate conditions in priority order**:
   - **Condition 1**: c AND d (App + subtotal ≥ 200) → true (Free shipping)
   - **Condition 2**: e AND f (store-brand + weekend) → true (CNY 20 off)
   - **Condition 3**: a OR b (first order or member) → false (both false)

3. **Apply the first true condition**:
   - If Condition 1 is true, apply "Free shipping".
   - If Condition 1 is false but Condition 2 is true, apply "CNY 20 off".
   - If all conditions are false, apply "No promotion".

## Cautions
- Ensure each of the six facts is used exactly once across conditions.
- The priority order of conditions determines the outcome. If Condition 1 is evaluated first and true, it overrides other conditions.
- The default "No promotion" is only used when all conditions are false.
- Membership status ("Regular customer") can override other conditions, as seen in OD-od03-h18.

Current observations and environment feedback always override this skill.