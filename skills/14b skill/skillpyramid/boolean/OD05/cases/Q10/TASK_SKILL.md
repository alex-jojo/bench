# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label (Double points, CNY 20 off, Free shipping, or No promotion) by evaluating three ordered conditions derived from six predefined order facts.

## Possible Strategies
1. Parse the order facts into boolean values for a-f
2. Evaluate conditions in strict sequence as defined by the store's promotion rules
3. Apply the first matching condition's associated promotion
4. Default to "No promotion" only when all conditions are explicitly false

## Retrieved Lessons
- From **promotion-evaluation-abstract-framework**: Conditions must be evaluated in sequence with strict fallback to "No promotion" when all conditions fail
- From **OD-od05-h13**: When merchandise subtotal ≥ CNY 200 (d) is true, "CNY 20 off" applies even if other conditions are also true
- From **OD-od05-h07**: Fact d (subtotal) alone is insufficient without other required conditions (e.g., membership status, product brands, or order channel)

## Execution Checklist
1. [Check] Confirm order facts:
   - a: false (prior_completed_orders = 2)
   - b: true (membership_status = "Member")
   - c: false (order_channel = "Website")
   - d: false (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86)
   - e: true (product_brands = "Includes a store-brand item")
   - f: true (order_day = "Saturday")
   
2. [Evaluate] First condition: Likely (b AND c) → false (c is false)
3. [Evaluate] Second condition: Likely (d AND e) → false (d is false)
4. [Evaluate] Third condition: Likely (e OR f) → true (both e and f are true)
5. [Apply] Promotion: "Free shipping" based on third condition match

## Cautions
- Conditions must be evaluated in strict sequence as defined by the store's rules
- Default to "No promotion" only when all three conditions are explicitly false
- Membership status "Regular customer" overrides "Member" status
- The exact mapping of conditions to promotions is not explicitly documented and must be inferred from historical feedback

Current observations and environment feedback always override this skill.