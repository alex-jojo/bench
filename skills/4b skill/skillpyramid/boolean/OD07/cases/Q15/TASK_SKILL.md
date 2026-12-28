# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on order attributes and condition priority.

## Possible Strategies
Evaluate conditions in order of precedence: first order (a), then member + store-brand (b and e), then weekend + subtotal (d and f). Apply the first true condition.

## Retrieved Lessons
- **CNY-20-OFF-PROMOTION**: (b AND e), (e AND f), (d AND f), or (a) are valid conditions for "CNY 20 off".
- **OD-od07-h14**: Saturday orders (f) trigger "Free shipping" when not covered by other conditions.
- **OD-od07-h09**: First-order customers (a) trigger "CNY 20 off".

## Execution Checklist
1. **Check a (first order)**: If `prior_completed_orders == 0`, apply "CNY 20 off".
2. **Check b and e (member + store-brand)**: If both are true, apply "CNY 20 off".
3. **Check d and f (subtotal + weekend)**: If both are true, apply "Free shipping".
4. **Default**: If none of the above, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order: a → (b and e) → (d and f).
- Prioritize "CNY 20 off" for (b and e) over "Free shipping" for (d and f) if both are true.
- Use "No promotion" only when all three conditions are false.

Current observations and environment feedback always override this skill.