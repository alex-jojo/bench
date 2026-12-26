# Promotion Evaluation Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label by evaluating three ordered conditions based on six binary facts (a-f) associated with an order.

## Possible Strategies
Evaluate the three ordered conditions sequentially, applying the first true condition. If all are false, apply the default "No promotion". Use fact combinations from retrieved examples to infer condition structures.

## Retrieved Lessons
- **ordered-condition-promotion-evaluation**: Conditions must be evaluated in a predefined order, with the first true condition determining the promotion.
- **OD-od02-h14**: Store-brand item (e) and subtotal ≥200 (d) may trigger "Double points" if those facts are part of the first condition.
- **OD-od02-h08**: When c (app) and d (subtotal) are false, even if e (store-brand) and f (weekend) are true, "No promotion" may apply if no condition includes those facts.

## Execution Checklist
1. **Parse order data** to determine truth values for facts a-f:
   - a = false (prior_completed_orders = 2)
   - b = true (membership_status = "Member")
   - c = false (order_channel = "Website")
   - d = false (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86)
   - e = true (product_brands = "Includes a store-brand item")
   - f = true (order_day = "Saturday")
2. **Evaluate first condition** based on fact combinations from retrieved examples:
   - Likely candidates: `a AND d` (CNY 20 off), `e AND d` (Double points), or `e AND f` (Free shipping). All fail here due to `d = false`.
3. **Evaluate second condition** if first is false:
   - If conditions include `e AND f` (Free shipping), this would be true. However, retrieved examples suggest `c AND f` (App + weekend) might be a more common trigger for "Free shipping", which fails here (`c = false`).
4. **Evaluate third condition** if second is false:
   - If conditions include `b AND c` (Member + App), this would fail (`c = false`).
5. **Apply default** ("No promotion") if all conditions are false.

## Cautions
- The exact structure of the three conditions is not explicitly provided; this skill relies on inferred patterns from retrieved examples.
- Avoid assuming conditions like `e OR f` (store-brand or weekend) unless explicitly supported by evidence.
- If the default "No promotion" is applied, ensure no valid condition was overlooked (e.g., `b AND a` for "Double points" if `a` were true).

Current observations and environment feedback always override this skill.