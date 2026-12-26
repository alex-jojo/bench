# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three ordered conditions composed of facts a-f, applying the first true condition and falling back to "No promotion" when all conditions fail.

## Possible Strategies
Evaluate the three ordered conditions in sequence using the six distinct facts (a-f) with AND/OR logic. Apply the first true condition's mapped promotion, defaulting to "No promotion" if none apply.

## Retrieved Lessons
- **promotion-condition-evaluator**: Evaluates three ordered conditions using six distinct facts (a-f) with AND/OR logic to select the first applicable promotion, defaulting to "No promotion" if all conditions fail.
- **OD-od05-h08**: When the order is placed via App (c) and on a weekend (f), the promotion is "CNY 20 off".
- **OD-od05-h17**: When the customer is a Member (b) and the merchandise subtotal is ≥ CNY 200 (d), the promotion is "Double points".
- **OD-od05-h14**: When the merchandise subtotal is ≥ CNY 200 (d) and the order includes a store-brand item (e), the promotion is "Free shipping".

## Execution Checklist
1. **Parse order details into the six binary facts (a-f):**
   - a: prior_completed_orders = 0 → false (value: 2)
   - b: membership_status = "Member" → false ("Regular customer")
   - c: order_channel = "App" → false ("Website")
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 → true (218)
   - e: product_brands = "Store-brand item" → false ("Third-party brands only")
   - f: order_day = Saturday/Sunday → true

2. **Evaluate the three ordered conditions:**
   - **Condition 1:** (b AND d) → false (b is false)
   - **Condition 2:** (c AND f) → false (c is false)
   - **Condition 3:** (d AND e) → false (e is false)

3. **Apply the first matching promotion from the condition-label mapping:**
   - None of the conditions are true.

4. **Default to "No promotion" if all conditions fail:**
   - All conditions are false, so the default applies.

## Cautions
- Requires explicit knowledge of the three ordered conditions and their promotion mappings.
- Assumes the six facts are distributed uniquely across the three conditions.
- Does not account for possible interactions between conditions (e.g., overlapping fact usage).
- Current observation shows no condition is met, so the default "No promotion" is applied.

Current observations and environment feedback always override this skill.