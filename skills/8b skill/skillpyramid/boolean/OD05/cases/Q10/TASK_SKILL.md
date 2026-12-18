# Promotion Selector by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion by evaluating conditions in priority order: first order (a), subtotal ≥ CNY 200 (d), and weekend purchase (f). If none are true, default to "No promotion".

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If a is false, verify if the subtotal meets the threshold (d). If true, apply "CNY 20 off".
3. If d is false, confirm if the order was placed on a weekend (f). If true, apply "Free shipping".
4. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **od-od05-h15**: Prioritize conditions a → d → f using the condition-priority-evaluator.
- **od-od05-h16**: Evaluate conditions a, d, f in strict priority order with a default of "No promotion".
- **od-od05-h18**: Apply "CNY 20 off" when d is true, overriding other conditions.

## Execution Checklist
- **Check first order (a)**: `prior_completed_orders == 0` → "Double points".
- **Check subtotal (d)**: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → "CNY 20 off".
- **Check weekend (f)**: `order_day in ["Saturday", "Sunday"]` → "Free shipping".
- **Default**: If all conditions fail, select "No promotion".

## Cautions
- Conditions are evaluated in strict priority order (a → d → f).
- Store-brand items (e) and membership status (b) do not override condition priority.
- Ensure the subtotal is calculated before discounts and excludes shipping.
Current observations and environment feedback always override this skill.