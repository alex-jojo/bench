# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct promotion label based on sequential evaluation of three fact-based conditions using the order's attributes.

## Possible Strategies
Evaluate three conditions in order using the six binary facts (a-f). The first true condition determines the promotion. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **ordered-condition-evaluation-for-promotion-assignment**: Provides the core logic for sequential condition evaluation
- **OD-od04-h05**: Demonstrates handling of membership status and order channel facts
- **OD-od04-h18**: Shows how to process order day and merchandise subtotal facts

## Execution Checklist
1. **Parse Facts**: 
   - a = prior_completed_orders == 0 (false here)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal >= 200 (true)
   - e = product_brands contains "store-brand" (false)
   - f = order_day is weekend (false)

2. **Evaluate Conditions**:
   - **Condition 1**: d (merchandise subtotal ≥ 200) → "Free shipping"
   - **Condition 2**: b AND c (member + app) → "Double points"
   - **Condition 3**: a AND e (first order + store-brand) → "CNY 20 off"

3. **Apply First True Condition**:
   - Condition 1 (d) is true → Apply "Free shipping"

4. **Default**: If all conditions false → "No promotion"

## Cautions
- Conditions must be evaluated in strict sequence
- Each of the six facts (a-f) must be used exactly once across conditions
- Default promotion is only applied when all three conditions are false
- The exact structure of conditions is inferred from historical examples

Current observations and environment feedback always override this skill.