# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on ordered logical conditions using factual predicates from the order details

## Possible Strategies
Evaluate three ordered conditions using the six provided facts (a-f), selecting the first true condition. If none are true, apply the default "No promotion". Conditions are structured using the six facts with each fact used exactly once across the three conditions.

## Retrieved Lessons
- From OD-od06-h15: When condition f (weekend order) is true, "Free shipping" applies. In this case, order_day is Wednesday so f is false.
- From OD-od06-h13: When d (subtotal ≥ CNY 200) and e (store-brand item) are both true, "CNY 20 off" applies. Here, e is false (third-party brands only).
- From promotion-condition-evaluation: The order of conditions is critical - earlier conditions override later ones. Each condition must be explicitly defined as a logical combination of facts.

## Execution Checklist
1. Parse order details to identify truth values of facts a-f:
   - a: false (prior_completed_orders = 2)
   - b: false (membership_status = "Regular customer")
   - c: false (order_channel = "Website")
   - d: true (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - e: false (product_brands = "Third-party brands only")
   - f: false (order_day = "Wednesday")

2. Evaluate conditions in order using determined truth values:
   - First condition: Likely involves f (weekend) - false
   - Second condition: Likely involves d AND e (subtotal ≥ 200 and store-brand item) - false
   - Third condition: Could involve c OR d (app or subtotal ≥ 200) - d is true but c is false

3. Select the first true condition's corresponding promotion:
   - None of the conditions are true based on available facts

4. Apply default promotion if all conditions are false:
   - Default "No promotion" applies when all three conditions are explicitly false

## Cautions
- Requires explicit mapping of conditions to promotions which is not provided in the task definition
- Assumes standard promotion logic based on typical retail practices
- The exact structure of conditions is not fully determined, but based on retrieved skills, no conditions are met in this case

Current observations and environment feedback always override this skill.