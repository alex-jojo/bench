# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based classification of promotions based on order facts (a-f) and ordered condition evaluation

## Possible Strategies
Evaluate three ordered conditions using the six order facts, selecting the first true condition or default if none apply. Conditions are derived from historical patterns in retrieved skills.

## Retrieved Lessons
- **OD-od10-h15** shows that conditions like `a AND d` (first order + subtotal ≥ CNY 200) trigger "Double points"
- **OD-od10-h03** confirms that `e AND d` (store-brand item + subtotal ≥ CNY 200) triggers "CNY 20 off"
- **OD-od10-h10** establishes that if `d` (subtotal ≥ CNY 200) is true but other required facts are false, the default "No promotion" may still apply

## Execution Checklist
1. **Parse order facts**:
   - a: `prior_completed_orders == 0` (false: 2 orders)
   - b: `membership_status == "Member"` (false: "Regular customer")
   - c: `order_channel == "App"` (false: "Website")
   - d: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (true: 218)
   - e: `product_brands == "Store-brand"` (false: "Third-party brands only")
   - f: `order_day == "Saturday" OR "Sunday"` (false: "Wednesday")

2. **Evaluate conditions in sequence**:
   - **Condition 1**: `a AND d` → false (a is false)
   - **Condition 2**: `e AND d` → false (e is false)
   - **Condition 3**: `(c OR f) AND d` → false (c and f are false)

3. **Select first true condition**:
   - All conditions are false → apply default

4. **Final decision**:
   - Default to "No promotion" as all conditions fail

## Cautions
- Conditions must be evaluated in strict sequence (order matters)
- Default is only used when all three conditions are false
- Each fact is used exactly once across conditions
- Avoid assuming conditions not explicitly supported by retrieved skills

Current observations and environment feedback always override this skill.