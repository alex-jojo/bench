# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate customer order facts (a-f) in a predefined sequence to apply the first matching promotion from a hierarchy of options: Double points, CNY 20 off, Free shipping, or No promotion.

## Possible Strategies
1. Map the six order facts (a-f) to the given order details.
2. Evaluate conditions in a prioritized sequence, applying the first true condition.
3. If no conditions match, apply the default "No promotion".

## Retrieved Lessons
- **promotion-evaluation-abstract-framework**: Conditions must be evaluated in a predefined sequence, with the first true condition determining the promotion.
- **OD-od05-h13**: When the merchandise subtotal (d) is true, "CNY 20 off" may be applied if it is the first condition evaluated.
- **OD-od05-h17**: When the merchandise subtotal (d) is true, "Free shipping" may be applied if it is the first condition evaluated, overriding other facts.

## Execution Checklist
1. **Map order facts to conditions**:
   - a = False (prior_completed_orders = 2)
   - b = False (membership_status = "Regular customer")
   - c = True (order_channel = "App")
   - d = True (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 ≥ 200)
   - e = False (product_brands = "Third-party brands only")
   - f = True (order_day = "Saturday")

2. **Evaluate conditions in sequence**:
   - **Condition 1**: Likely (c AND d) → "CNY 20 off" (based on OD-od05-h13).
   - **Condition 2**: If Condition 1 is false, check (d AND f) → "Free shipping" (based on OD-od05-h17).
   - **Condition 3**: If Conditions 1 and 2 are false, check (e OR a) → "Double points" (but e and a are false here).

3. **Apply the first true condition**:
   - Since (c AND d) is true, "CNY 20 off" is applied.

## Cautions
- The exact order of conditions is not explicitly defined and may vary per instance.
- Ensure that each fact (a-f) is used exactly once across the three conditions.
- Default to "No promotion" only if all three conditions are false.

Current observations and environment feedback always override this skill.