# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using the six facts (a-f) to determine the first applicable promotion. If none match, apply the default "No promotion".

## Possible Strategies
1. Check if condition 1 (a AND b) is true for "Double points"
2. Check if condition 2 (c AND d) is true for "Free shipping"
3. Check if condition 3 (e) is true for "CNY 20 off"
4. If all conditions are false, apply "No promotion"

## Retrieved Lessons
- **OD-od11-h09**: Free shipping applies when c (app) AND d (subtotal ≥200) are true. This condition is evaluated second in priority.
- **promotion-condition-evaluation**: Conditions must be evaluated in a fixed order. All six facts are used exactly once across the three conditions.
- **OD-od11-h05**: "CNY 20 off" applies when e (store-brand item) is true. This is the third condition in priority.

## Execution Checklist
1. **Check condition 1**: 
   - Verify if a (prior_completed_orders = 0) AND b (membership_status = "Member") are both true.
   - If true, apply "Double points" promotion.
2. **Check condition 2** (if condition 1 is false):
   - Verify if c (order_channel = "App") AND d (merchandise_subtotal ≥ CNY 200) are both true.
   - If true, apply "Free shipping" promotion.
3. **Check condition 3** (if conditions 1 and 2 are false):
   - Verify if e (product_brands = "Store-brand") is true.
   - If true, apply "CNY 20 off" promotion.
4. **Default** (if all conditions are false):
   - Apply "No promotion".

## Cautions
- The six facts (a-f) must be used exactly once across the three conditions.
- The order of evaluation is critical: condition 1 (a AND b) > condition 2 (c AND d) > condition 3 (e).
- The current order_channel is "Website" (not "App"), so condition 2 is false.
- The product_brands are "Third-party brands only", so condition 3 is false.
- The first true condition (a AND b) applies "Double points" in this case.

Current observations and environment feedback always override this skill.