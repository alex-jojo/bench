# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using facts a-f to determine the correct promotion from four options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Check if first condition (a AND d) is true → "CNY 20 off"
2. If false, check second condition (e) → "Free shipping"
3. If false, check third condition (c AND b) → "Double points"
4. If all false, apply default "No promotion"

## Retrieved Lessons
- **od-od02-h10**: Confirms (a AND d) triggers "CNY 20 off" for first-time customers with subtotal ≥ CNY 200
- **od-od02-h17**: Validates that presence of store-brand item (e) triggers "Free shipping"
- **od-od02-h02**: Establishes (c AND b) as condition for "Double points" when order is via app by Member

## Execution Checklist
1. Confirm a (prior_completed_orders = 0) and d (subtotal ≥ CNY 200) are true:
   - a = true (0 prior orders)
   - d = true (218 ≥ 200)
   - If both true, apply "CNY 20 off"
2. If step 1 false, check e (store-brand item present):
   - e = true (Includes a store-brand item)
   - If true, apply "Free shipping"
3. If steps 1-2 false, check c (order via app) AND b (Member status):
   - c = false (Website)
   - b = false (Regular customer)
   - If both true, apply "Double points"
4. If all conditions false, apply "No promotion"

## Cautions
- Ensure condition order is strictly followed (first true condition wins)
- Verify fact assignments avoid duplication across conditions
- Membership status "Regular customer" explicitly negates fact b (Member)
- Order channel "Website" negates fact c (App)

Current observations and environment feedback always override this skill.