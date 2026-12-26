# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using the six facts (a-f) to select the first applicable promotion from four options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
Evaluate conditions in sequence, applying the first true condition. Use the following inferred condition structure based on retrieved skills:
1. Check if the order is a first-time member's (a AND b) → "Double points"
2. Check if the order is via app with subtotal ≥ CNY 200 (c AND d) → "CNY 20 off"
3. Check if the order includes a store-brand item and was placed on weekend (e AND f) → "Free shipping"

## Retrieved Lessons
- From **OD-od01-h13**: When c (app) and d (subtotal ≥ CNY 200) are true, apply "CNY 20 off".
- From **OD-od01-h01**: When d (subtotal ≥ CNY 200) and e (store-brand item) are true, apply "Free shipping" if evaluated before other conditions.
- From **evaluate-ordered-promotion-conditions**: Conditions must be evaluated in strict order, with the first true condition determining the promotion.

## Execution Checklist
1. Parse order facts into boolean values:
   - a = prior_completed_orders == 0
   - b = membership_status == "Member"
   - c = order_channel == "App"
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200
   - e = product_brands == "Includes a store-brand item"
   - f = order_day is Saturday or Sunday
2. Evaluate conditions in sequence:
   - If a AND b are true → "Double points"
   - Else if c AND d are true → "CNY 20 off"
   - Else if e AND f are true → "Free shipping"
   - Else → "No promotion"

## Cautions
- Ensure each of the six facts is used exactly once across conditions.
- Order of condition evaluation is critical; do not assume any order not explicitly defined.
- Avoid applying promotions that require facts not present in the order (e.g., "Double points" requires b = "Member", which is false in this case).

Current observations and environment feedback always override this skill.