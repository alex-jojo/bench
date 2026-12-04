# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate customer order facts (a-f) to determine the first applicable promotion from a predefined hierarchy, with fallback to "No promotion" if no conditions match.

## Possible Strategies
1. Parse order data to extract facts a-f
2. Use the predefined condition hierarchy to evaluate in sequence
3. Apply the first matching condition's promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- promotion-evaluation-abstract-framework: Ordered condition evaluation with fallback to "No promotion" when all conditions fail
- promotion-evaluation-framework: Core logic for promotion matching using a prioritized sequence of conditions
- OD-od05-h07: Fact parsing for order attributes and understanding that individual facts may not be sufficient for promotions
- OD-od05-h13: Subtotal ≥ CNY 200 (d) can trigger "CNY 20 off" when it's the first matching condition
- OD-od05-h14: Combinations like (d AND e) may trigger "Free shipping"
- OD-od05-h01: Conditions like (a AND d) can trigger "CNY 20 off"

## Execution Checklist
1. **Parse order facts**:
   - a: prior_completed_orders = 0 (true)
   - b: membership_status = "Member" (true)
   - c: order_channel = "Website" (false)
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (false)
   - e: product_brands includes store-brand item (true)
   - f: order_day is Saturday/Sunday (true)

2. **Evaluate conditions in sequence**:
   - Condition 1: (a AND d) → false (d is false)
   - Condition 2: (b AND c) → false (c is false)
   - Condition 3: (e AND f) → true (both facts are true)

3. **Apply the first true condition**:
   - Condition 3 (e AND f) maps to "Free shipping"

4. **Default if all conditions false**:
   - Not needed here since condition 3 is true

## Cautions
- Conditions must be evaluated in the exact sequence defined by the store's rules
- Default to "No promotion" only when all three conditions are false
- Avoid assuming condition order unless explicitly documented
- Fact d (subtotal ≥ 200) alone may not be sufficient without other facts
- Order channel (c) and weekend (f) may be critical for certain promotions

Current observations and environment feedback always override this skill.