# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply promotion rules by evaluating order facts (a-f) in priority order, selecting the first matching condition or defaulting to "No promotion".

## Possible Strategies
Evaluate conditions in sequence using the six order facts (a-f), selecting the first true condition. If none apply, use the default "No promotion".

## Retrieved Lessons
- promotion-application-logic: Conditions must be evaluated in priority order, using each fact exactly once across all conditions.
- OD-od03-h17: Subtotal ≥ CNY 200 (d) is evaluated first and maps to "CNY 20 off".
- OD-od03-h13: App + subtotal ≥ 200 (c AND d) maps to "Free shipping".

## Execution Checklist
1. Parse order data into facts:
   - a: `prior_completed_orders == 0` (False, 2 orders)
   - b: `membership_status == "Member"` (False, "Regular customer")
   - c: `order_channel == "App"` (True)
   - d: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (True, 218)
   - e: `product_brands == "Store-brand"` (False, "Third-party brands only")
   - f: `order_day == "Saturday" OR "Sunday"` (True, Saturday)

2. Evaluate conditions in priority order:
   - **Condition 1:** `d` (True) → "CNY 20 off"
   - **Condition 2:** `c AND f` (True) → "Free shipping"
   - **Condition 3:** `a OR b` (False) → "Double points"

3. Select the first true condition (Condition 1: d) → Apply "CNY 20 off".

## Cautions
- Conditions must use each fact exactly once across all three conditions.
- Default "No promotion" is only used if all conditions are false.
- Order of condition evaluation is critical to the final result.

Current observations and environment feedback always override this skill.