# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six distinct customer/order facts (a-f) to select the first applicable promotion from four options.

## Possible Strategies
1. Parse order data into binary facts (a-f)
2. Evaluate conditions in sequence using non-overlapping fact combinations
3. Apply the first true condition or default to "No promotion"

## Retrieved Lessons
- promotion-rule-evaluation: Structured evaluation of three conditions using six facts
- promotion-evaluation-system-design: Framework for ordered condition evaluation
- OD-od04-h18: Contextual handling of third-party brands and order days
- OD-od04-h17: Condition structure using (a&b), (c&e), (d&f)
- OD-od04-h09: Priority of conditions with weekend membership

## Execution Checklist
1. **Parse Facts**:
   - a = prior_completed_orders == 0? (False: 2 orders)
   - b = membership_status == "Member"? (True)
   - c = order_channel == "App"? (True)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200? (True: 218)
   - e = product_brands contains "store-brand"? (False: third-party only)
   - f = order_day is Saturday/Sunday? (False: Wednesday)

2. **Evaluate Conditions**:
   - **Condition 1**: a AND b → False (a is false)
   - **Condition 2**: c AND e → False (e is false)
   - **Condition 3**: d AND f → False (f is false)

3. **Apply Default**: 
   - All conditions false → "No promotion"

## Cautions
- Conditions must use all six facts exactly once
- Evaluation order determines outcome
- Default case must be explicitly handled
- Third-party brands explicitly negate fact e
- Weekend orders (fact f) are critical for some promotions

Current observations and environment feedback always override this skill.