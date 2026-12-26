# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating customer order facts (a-f) in a predefined sequence, with fallback to "No promotion" if no conditions match.

## Possible Strategies
1. Parse the order facts into the six variables (a-f)
2. Evaluate the three ordered conditions sequentially, using the first true condition to determine the promotion
3. Apply the default "No promotion" if all conditions are false

## Retrieved Lessons
- From **promotion-evaluation-abstract-framework**: Conditions must be evaluated in sequence as defined by the store's rules, with fallback to "No promotion" only when all conditions are false.
- From **OD-od05-h13**: If merchandise subtotal ≥ CNY 200 (d) is true, "CNY 20 off" is applied as the first condition.
- From **OD-od05-h09**: Conditions could involve combinations like (c AND d) for "CNY 20 off" or (e OR f) for "Free shipping".

## Execution Checklist
1. **Parse order facts**:
   - a: prior_completed_orders == 0? (False, 2 orders exist)
   - b: membership_status == "Member"? (False, "Regular customer")
   - c: order_channel == "App"? (True)
   - d: merchandise_subtotal ≥ CNY 200? (True, 218 CNY)
   - e: product_brands includes store-brand item? (True)
   - f: order_day is Saturday or Sunday? (False, Wednesday)

2. **Evaluate conditions in order**:
   - **Condition 1**: Likely (c AND d) → True (App + subtotal ≥ 200) → "CNY 20 off"
   - **Condition 2**: If Condition 1 is false, check (e OR f) → True (store-brand item) → "Free shipping"
   - **Condition 3**: If Conditions 1-2 are false, check (a OR b) → False → Default "No promotion"

3. **Apply first true condition**:
   - Since Condition 1 (c AND d) is true, apply "CNY 20 off"

## Cautions
- Ensure conditions are evaluated in the exact specified order (unknown but inferred from retrieved skills).
- Verify that each of the six facts is used exactly once across conditions.
- Confirm that "Regular customer" explicitly negates membership status (b).
- Default to "No promotion" only if all conditions are false.

Current observations and environment feedback always override this skill.