# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six distinct facts (a-f) with AND/OR logic to select the first applicable promotion, defaulting to "No promotion" if all conditions fail.

## Possible Strategies
1. Parse order facts into boolean values for a-f
2. Evaluate three ordered conditions using the facts
3. Select the first true condition's corresponding promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- promotion-condition-evaluator: Evaluates three ordered conditions using six distinct facts (a-f) with AND/OR logic to select the first applicable promotion
- OD-od05-h17: Skill for Future Cases with relevant terms for order evaluation
- OD-od05-h15: Provisional Skill for handling store-brand items and membership status

## Execution Checklist
1. **Parse Facts**: 
   - a = (prior_completed_orders == 0) → True
   - b = (membership_status == "Member") → False
   - c = (order_channel == "App") → True
   - d = (merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200) → False
   - e = (product_brands includes store-brand item) → True
   - f = (order_day is Saturday or Sunday) → False

2. **Evaluate Conditions in Order**:
   - **Condition 1**: (c AND f) → (True AND False) = False
   - **Condition 2**: (a AND b) → (True AND False) = False
   - **Condition 3**: (d OR e) → (False OR True) = True

3. **Select Promotion**:
   - Condition 3 is true → Apply "Free shipping" (based on OD-od05-h14 where (d OR e) triggers "Free shipping")

## Cautions
- Conditions must be evaluated in strict order
- Each fact is used exactly once across conditions
- Default only applies when all conditions are false
- The mapping of conditions to labels is empirical and must be validated against historical submissions

Current observations and environment feedback always override this skill.