# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based classification of promotions based on order facts (a-f) and structured conditions

## Possible Strategies
Evaluate three ordered conditions using boolean facts a-f, selecting the first true condition or default if all fail. Conditions likely involve combinations of:
- a (first order) and d (subtotal ≥ CNY 200) → "Double points"
- e (store-brand item) and d (subtotal ≥ CNY 200) → "CNY 20 off"
- f (weekend order) and other facts → "Free shipping"

## Retrieved Lessons
- **OD-od10-h03**: Confirmed that e AND d triggers "CNY 20 off" when both facts are true
- **OD-od10-h15**: Confirmed that a AND d triggers "Double points" for first-time orders with high subtotal
- **OD-od10-h10**: Demonstrated that d (subtotal ≥ CNY 200) is a critical gatekeeper for promotions

## Execution Checklist
1. Parse order facts into boolean variables:
   - a: prior_completed_orders = 0 → TRUE
   - b: membership_status = "Regular customer" → FALSE
   - c: order_channel = "Website" → FALSE
   - d: merchandise_subtotal_cny ≥ 200 → TRUE
   - e: product_brands = "Includes a store-brand item" → TRUE
   - f: order_day = "Wednesday" → FALSE

2. Evaluate conditions in order:
   - **First condition**: a AND d → TRUE (first-time order with subtotal ≥ CNY 200)
   - **Second condition**: e AND d → TRUE (store-brand item with subtotal ≥ CNY 200)
   - **Third condition**: f AND (any other fact) → FALSE (order on Wednesday)

3. Select first true condition:
   - The first condition (a AND d) is true, so "Double points" applies

4. Default to "No promotion" if all conditions fail

## Cautions
- Conditions are not explicitly defined in the task, requiring inference from examples
- Must accurately map facts to conditions based on retrieved skills
- Default option must be explicitly considered if all conditions fail
- Order of condition evaluation is critical for correct promotion selection

Current observations and environment feedback always override this skill.