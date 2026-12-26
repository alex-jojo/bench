# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate logical conditions composed of order facts to select the first applicable promotion from four options, with a fallback to "No promotion" if all conditions fail.

## Possible Strategies
1. Parse order data into six predefined facts (a-f)
2. Evaluate three ordered logical conditions in sequence
3. Select the first true condition's mapped promotion
4. Apply default if no conditions are met

## Retrieved Lessons
- **promotion-condition-evaluation**: Abstract pattern for evaluating ordered logical conditions to select the first applicable promotion with a fallback default
- **OD-od06-h15**: If `f` (weekend order) is true, "Free shipping" applies first, overriding other promotions
- **OD-od06-h16**: If `b` (member) AND `e` (store-brand item) are true, "CNY 20 off" applies
- **OD-od06-h13**: If `d` (subtotal ≥ CNY 200) AND `e` (store-brand item) are true, "CNY 20 off" applies
- **OD-od06-h06**: If `a` (first order) AND `b` (member) AND `e` (store-brand item) are true, "Double points" applies

## Execution Checklist
1. **Parse Facts**:
   - a = False (prior_completed_orders = 2)
   - b = True (membership_status = "Member")
   - c = True (order_channel = "App")
   - d = False (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86 < 200)
   - e = True (product_brands = "Includes a store-brand item")
   - f = True (order_day = "Saturday")

2. **Evaluate Conditions in Order**:
   - **Condition 1**: Check if `f` (weekend) is true → "Free shipping" applies (from OD-od06-h15)
   - **Condition 2**: If Condition 1 fails, check if `b` AND `e` are true → "CNY 20 off" applies (from OD-od06-h16)
   - **Condition 3**: If Conditions 1-2 fail, check if `d` AND `e` are true → "CNY 20 off" applies (from OD-od06-h13)

3. **Apply Default**:
   - If all conditions fail, apply "No promotion"

## Cautions
- Conditions are not explicitly provided, requiring inference from fact patterns
- Default promotion mapping is unknown without full condition definitions
- Fact interpretation depends on precise definitions (e.g., "Regular customer" negates membership status)
- Order of conditions is critical - earlier conditions override later ones
- Historical feedback only rules out incorrect labels, not confirming the correct one

Current observations and environment feedback always override this skill.