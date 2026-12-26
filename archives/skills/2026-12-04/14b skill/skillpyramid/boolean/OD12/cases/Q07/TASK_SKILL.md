# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using boolean facts about the order to select the correct promotion from four options.

## Possible Strategies
1. Parse order details into boolean facts a-f
2. Evaluate conditions in strict sequential order
3. Apply the first matching condition's promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- From OD-od12-h04: Condition (a AND d) → "CNY 20 off" when first order and subtotal ≥ 200
- From OD-od12-h02: Condition (b AND c) → "CNY 20 off" when member and app order
- From promotion-evaluation-logic: Conditions must be evaluated in strict order with unique fact combinations

## Execution Checklist
1. **Parse Facts**:
   - a = prior_completed_orders == 0 (True)
   - b = membership_status == "Member" (False)
   - c = order_channel == "App" (True)
   - d = merchandise_subtotal ≥ 200 (False)
   - e = product_brands includes store-brand (True)
   - f = order_day is Saturday/Sunday (False)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: a AND d → False (d is 86 < 200)
   - **Condition 2**: b AND c → False (b is "Regular customer")
   - **Condition 3**: e → True (includes store-brand item)

3. **Apply Promotion**:
   - Condition 3 matches → "Free shipping" applies

## Cautions
- Conditions must be evaluated in the exact specified order
- Each condition must use unique facts not overlapping with earlier conditions
- Default "No promotion" only applies when all conditions are false
- Current observations always override this skill

Current observations and environment feedback always override this skill.