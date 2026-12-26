# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate customer order facts (a-f) in a predefined sequence to determine the first applicable promotion, with fallback to "No promotion" if no conditions match.

## Possible Strategies
1. Parse the order facts (a-f) from the input data
2. Evaluate three ordered conditions sequentially using the facts
3. Apply the first matching promotion from the hierarchy: Double points, CNY 20 off, Free shipping, No promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- From promotion-evaluation-abstract-framework: Conditions must be evaluated in strict sequence, with the first matching condition determining the promotion
- From OD-od05-h13: When merchandise subtotal ≥ CNY 200 (d), "CNY 20 off" is typically applied as the first condition
- From OD-od05-h07: Fact d (subtotal ≥ 200) alone is insufficient without other required conditions being met

## Execution Checklist
1. Identify the six order facts:
   - a: prior_completed_orders = 0 (true)
   - b: membership_status = "Regular customer" (false)
   - c: order_channel = "App" (true)
   - d: merchandise_subtotal ≥ CNY 200 (true)
   - e: product_brands includes store-brand item (true)
   - f: order_day = Saturday (true)

2. Evaluate conditions in sequence:
   - First condition: Likely (a AND d) or (c AND d) based on historical patterns
   - Second condition: Could involve (e OR f) or (b AND c)
   - Third condition: Remaining combination of facts

3. Apply the first matching promotion:
   - If (a AND d) is true → "CNY 20 off"
   - If (c AND d) is true → "CNY 20 off"
   - If (e OR f) is true → "Free shipping"
   - If no conditions match → "No promotion"

## Cautions
- Conditions must be evaluated in strict order as defined by the store's rules
- Membership status "Regular customer" explicitly negates condition b
- Each of the six facts must be used exactly once across conditions
- Historical feedback shows that fact d (subtotal ≥ 200) alone is insufficient without other conditions being met

Current observations and environment feedback always override this skill.