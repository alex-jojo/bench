# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six distinct facts (a-f) to select the first applicable promotion from four options. Each fact is used exactly once across conditions.

## Possible Strategies
1. Parse order data into the six defined facts (a-f)
2. Evaluate conditions in specified order using fact combinations
3. Select the first true condition's mapped promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- **promotion-rule-evaluation**: Use six facts in three conditions to select promotions
- **promotion-evaluation-system-design**: Structured framework with three conditions using all six facts
- **promotion-evaluation-framework**: Abstract framework for evaluating promotions with three conditions
- **OD-od04-h17**: Conditions likely structured as (a AND b), (c AND e), (d AND f)
- **OD-od04-h09**: If (b AND f) is a condition, it may override other promotions

## Execution Checklist
1. **Parse Facts**: 
   - a = prior_completed_orders == 0 (false, 2 orders)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (true, 218)
   - e = product_brands includes store-brand item (true)
   - f = order_day is Saturday/Sunday (true)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: a AND b → false (a is false)
   - **Condition 2**: c AND e → true (both true)
   - **Condition 3**: d AND f → true (both true, but condition 2 already triggered)

3. **Map to Promotion**:
   - If Condition 1 is true → "Double points"
   - If Condition 2 is true → "CNY 20 off"
   - If Condition 3 is true → "Free shipping"
   - Default → "No promotion"

4. **Final Decision**: 
   - Condition 2 is true → Apply "CNY 20 off"

## Cautions
- Ensure each fact is used exactly once across conditions
- Maintain strict evaluation order of conditions
- Handle default case when all conditions are false
- If conditions include (b AND f), it may override other promotions (e.g., "Free shipping" in OD-od04-h09)

Current observations and environment feedback always override this skill.