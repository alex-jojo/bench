# Promotion Assignment Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions composed of specific fact combinations to determine the applicable promotion, with the first true condition dictating the outcome. If all conditions fail, apply the default "No promotion".

## Possible Strategies
1. Parse the six binary facts (a-f) from the input
2. Evaluate three predefined conditions in sequence, checking for the first true condition
3. Apply the corresponding promotion for the first true condition
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- From **promotion-assignment-sequential-evaluation**: Conditions must be evaluated in strict order, with each fact used exactly once across all conditions. The default is only used when all conditions fail.
- From **OD-od09-h12**: When membership status (b) is true and no other conditions are met, "Double points" is the correct promotion.
- From **OD-od09-h14**: If membership (b) and subtotal ≥ CNY200 (d) are both true, "CNY 20 off" applies.
- From **OD-od09-h08**: When subtotal ≥ CNY200 (d) and weekend order (f) are true, "CNY 20 off" is applied.

## Execution Checklist
1. **Parse order facts**:
   - a: False (prior_completed_orders = 2)
   - b: True (membership_status = "Member")
   - c: False (order_channel = "Website")
   - d: False (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86)
   - e: False (product_brands = "Third-party brands only")
   - f: True (order_day = "Saturday")

2. **Evaluate conditions in sequence**:
   - **Condition 1**: b (Member) → "Double points" (supported by OD-od09-h12)
   - **Condition 2**: d (subtotal ≥ 200) AND f (weekend) → "CNY 20 off" (supported by OD-od09-h08)
   - **Condition 3**: e (store-brand item) AND f (weekend) → "Free shipping" (not applicable here as e is false)

3. **Apply the first true condition**:
   - Condition 1 is true (b = true), so "Double points" is selected.

4. **Default fallback**:
   - Only used if all three conditions are false.

## Cautions
- Ensure each fact is used exactly once across conditions.
- Evaluation order strictly determines the outcome.
- Do not assume conditions not explicitly defined in the task.
- The default "No promotion" is only applied when all conditions fail.

Current observations and environment feedback always override this skill.