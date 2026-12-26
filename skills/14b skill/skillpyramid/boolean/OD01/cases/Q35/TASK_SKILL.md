# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the first applicable promotion from four options ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions using facts a-f.

## Possible Strategies
Evaluate three ordered conditions sequentially using the six binary facts (a-f) about the order. Apply the first true condition's corresponding promotion. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **evaluate-ordered-promotion-conditions**: Provides abstract framework for sequential condition evaluation.
- **OD-od01-h06**: Demonstrates handling of order_day, membership_status, and product_brands when all facts are false.
- **OD-od01-h19**: Highlights the need to verify if additional facts (e.g., subtotal, channel) are required for promotions even if one condition is met.
- **OD-od01-h13**: Shows that if `c` (app order) AND `d` (subtotal ≥ CNY 200) are true, "CNY 20 off" applies.
- **OD-od01-h09**: Suggests potential conditions like `a AND b` for "Double points" or `e AND f` for "Free shipping".
- **OD-od01-h11**: Indicates that "CNY 20 off" may override other promotions if the first condition checks `a AND c AND d`.

## Execution Checklist
1. Parse order data into facts a-f:
   - a: prior_completed_orders == 0? (False, 2 orders)
   - b: membership_status == "Member"? (False, "Regular customer")
   - c: order_channel == "App"? (False, "Website")
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200? (False, 86)
   - e: product_brands includes store-brand? (False, "Third-party only")
   - f: order_day is Saturday/Sunday? (True)

2. Evaluate three ordered conditions sequentially:
   - Condition 1: Likely `a AND b` (Double points) → False (a and b are false)
   - Condition 2: Likely `c AND d` (CNY 20 off) → False (c and d are false)
   - Condition 3: Likely `e AND f` (Free shipping) → False (e is false, f is true)

3. If all conditions are false, apply default "No promotion".

## Cautions
- Requires explicit condition definitions to function; assumes standard condition ordering not specified in task context.
- Avoid assumptions about untested promotion rules (e.g., "Free shipping" might require different fact combinations).
- Always verify if additional facts are required for promotions even if one condition is met.

Current observations and environment feedback always override this skill.