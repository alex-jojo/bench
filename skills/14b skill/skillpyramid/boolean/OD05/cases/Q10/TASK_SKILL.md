# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three ordered conditions composed of facts a-f, applying the first true condition and falling back to "No promotion" when all conditions fail.

## Possible Strategies
Evaluate conditions in fixed order using the six distinct facts (a-f). Apply the first true condition's mapped promotion, defaulting to "No promotion" if all conditions fail.

## Retrieved Lessons
- **OD-od05-h08**: When order_channel = "App" (c) AND order_day = "Saturday" (f), apply "CNY 20 off".
- **OD-od05-h17**: When membership_status = "Member" (b) AND merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (d), apply "Double points".
- **OD-od05-h05**: When merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (d) AND order_day = "Saturday" (f), apply "Free shipping".

## Execution Checklist
1. **Check Condition 1**: (c AND f) → If true, apply "CNY 20 off".
   - Current values: order_channel = "Website" (c = false), order_day = "Saturday" (f = true) → Condition 1 is false.
2. **Check Condition 2**: (b AND d) → If true, apply "Double points".
   - Current values: membership_status = "Member" (b = true), merchandise_subtotal_cny_before_discounts_excluding_shipping = 86 (d = false) → Condition 2 is false.
3. **Check Condition 3**: (d AND e) → If true, apply "Free shipping".
   - Current values: merchandise_subtotal_cny_before_discounts_excluding_shipping = 86 (d = false), product_brands = "Includes a store-brand item" (e = true) → Condition 3 is false.
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Each of the six facts (a-f) must be used exactly once across the three conditions.
- Conditions must be evaluated in fixed order (Condition 1 → Condition 2 → Condition 3).
- Environment feedback may override fact interpretations or condition mappings.

Current observations and environment feedback always override this skill.