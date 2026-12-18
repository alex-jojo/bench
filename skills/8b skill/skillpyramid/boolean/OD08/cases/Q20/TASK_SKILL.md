# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion by evaluating order conditions in sequence, using the first true condition to select the promotion. If all conditions fail, use the default promotion.

## Possible Strategies
1. Identify which of the six facts (a-f) apply to the order.
2. Map these facts to the three ordered conditions.
3. Use feedback to eliminate incorrect promotion options.
4. Select the first valid condition's promotion or default.

## Retrieved Lessons
- **OD-od08-h17**: Feedback rules out "Double points" as a valid option.
- **OD-od08-h02**: Conditions c (app) and d (subtotal) are critical evaluation points.
- **OD-od08-h07**: Subtotal thresholds (d) strongly influence promotion selection.
- **OD-od08-h04**: Store-brand items (e) trigger a promotion if no other conditions are met.
- **OD-od08-h11**: All six facts being true leads to "Double points" if condition 1 (a, b, c) is prioritized.

## Execution Checklist
1. **Check Order Facts**: 
   - `prior_completed_orders` (a): 2 → false
   - `membership_status` (b): "Regular customer" → false
   - `order_channel` (c): "App" → true
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping` (d): 86 → false
   - `product_brands` (e): "Third-party brands only" → false
   - `order_day` (f): "Wednesday" → false
2. **Evaluate Conditions**:
   - If condition 1 (e.g., `a and b and c`) is true → "Double points" (but feedback rules this out).
   - If condition 2 (e.g., `d and e`) is true → "CNY 20 off" or "Free shipping".
   - If condition 3 (e.g., `f`) is true → "Free shipping".
3. **Default to "No promotion"** if all conditions are false.

## Cautions
- Feedback only rules out submitted options, not confirms others.
- Conditions must use all six facts exactly once.
- Subtotal thresholds (d) are critical for discount promotions.
- If no conditions are met, the default "No promotion" applies.

Current observations and environment feedback always override this skill.