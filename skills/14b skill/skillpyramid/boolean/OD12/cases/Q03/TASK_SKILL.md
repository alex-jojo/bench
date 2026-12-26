# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate customer order facts against three ordered conditions to select the correct promotion label from [Double points, CNY 20 off, Free shipping, No promotion]

## Possible Strategies
1. Parse order facts into the six defined conditions (a-f)
2. Evaluate conditions in sequence according to their priority
3. Map the first true condition to its corresponding promotion
4. Default to "No promotion" if no conditions are met

## Retrieved Lessons
- **promotion-evaluation-logic**: Sequential evaluation of conditions with default fallback
- **OD-od12-h04**: Numeric thresholds (e.g., CNY 200 subtotal) are critical for "CNY 20 off"
- **OD-od12-h12**: Conditions are evaluated in strict order: (a AND b) → (c AND d) → (e AND f)

## Execution Checklist
1. Confirm order facts:
   - a: prior_completed_orders = 0 (true)
   - b: membership_status = "Member" (false)
   - c: order_channel = "App" (true)
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (true)
   - e: product_brands includes store-brand item (true)
   - f: order_day is Saturday/Sunday (false)

2. Evaluate conditions in sequence:
   - **Condition 1**: a AND b → false (b is false)
   - **Condition 2**: c AND d → true (both facts are true)
   - **Condition 3**: e AND f → false (f is false)

3. Apply the first true condition:
   - Condition 2 (c AND d) maps to "CNY 20 off"

4. If all conditions false, apply default "No promotion"

## Cautions
- Conditions must be evaluated in strict order (a AND b first, then c AND d, then e AND f)
- Each of the six facts must be used exactly once across conditions
- The default "No promotion" should only be applied when all three conditions are explicitly false
- Membership status (b) and order day (f) are critical for higher-priority conditions

Current observations and environment feedback always override this skill.