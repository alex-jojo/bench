# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the six order facts and the three ordered conditions defined in the task structure.

## Possible Strategies
1. Evaluate the three ordered conditions in sequence:
   - Condition 1: (a AND b) → "Double points" (first order + member)
   - Condition 2: (c AND d) → "CNY 20 off" (app + CNY200+ subtotal)
   - Condition 3: (e OR f) → "Free shipping" (store-brand item or weekend order)
2. If none of the conditions are met, apply the default "No promotion"

## Retrieved Lessons
- From **check-merchandise-subtotal-for-cny20-off**: Verify the subtotal threshold for CNY 20 off eligibility by checking if d ≥ CNY 200
- From **OD-od11-h16**: When evaluating weekend app orders, explicitly confirm that the order lacks store-brand items (¬e) and has prior orders (¬a) to avoid incorrect promotion application
- From **OD-od11-h04**: Conditions are evaluated in strict order, and the mapping to labels is: 
  - Condition 1 → "Double points"
  - Condition 2 → "CNY 20 off"
  - Condition 3 → "Free shipping"
  - Default → "No promotion"

## Execution Checklist
1. Check if **Condition 1** (a AND b) is true:
   - a = prior_completed_orders == 0? (False, 2 orders exist)
   - b = membership_status == "Member"? (False, "Regular customer")
   - If both true → Apply "Double points"

2. If Condition 1 is false, check **Condition 2** (c AND d):
   - c = order_channel == "App"? (True)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200? (False, 86 CNY)
   - If both true → Apply "CNY 20 off"

3. If Condition 2 is false, check **Condition 3** (e OR f):
   - e = product_brands contains "store-brand"? (False, "Third-party brands only")
   - f = order_day is Saturday or Sunday? (True)
   - If either true → Apply "Free shipping"

4. If all conditions are false, apply the default: "No promotion"

## Cautions
- Membership status "Regular customer" explicitly negates condition 1 (b)
- The subtotal (d) must be evaluated **before** checking other factors for "CNY 20 off"
- Always follow the strict condition evaluation order: Condition 1 → Condition 2 → Condition 3 → Default
- "Free shipping" applies even if only one of (e OR f) is true

Current observations and environment feedback always override this skill.