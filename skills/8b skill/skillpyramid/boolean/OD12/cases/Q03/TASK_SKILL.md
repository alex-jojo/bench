# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion based on the order conditions, applying the first true condition in the specified order.

## Possible Strategies
Evaluate the conditions in the order: a (first order) → e (store-brand item) → d (subtotal ≥200). If none are true, apply the default "No promotion".

## Retrieved Lessons
- **OD-od12-h10**: Prioritize "Double points" for new customers (a = true).
- **OD-od12-h20**: "Free shipping" applies if store-brand (e) and weekend (f) are true.
- **OD-od12-h13**: "CNY 20 off" applies if membership (b) and weekend (f) are true.

## Execution Checklist
1. **Check if the customer has no prior orders (a = true)**:
   - If true, apply **"Double points"**.
2. **If a is false, check if the order includes a store-brand item (e = true)**:
   - If true, apply **"Free shipping"**.
3. **If e is false, check if the subtotal meets the threshold (d = true)**:
   - If true, apply **"CNY 20 off"**.
4. **If all conditions are false, apply the default: "No promotion"**.

## Cautions
- Conditions must be evaluated in the strict order: a → e → d.
- Ensure the order day (f) and membership status (b) are not overriding conditions unless explicitly part of the evaluated sequence.
- The default "No promotion" applies only if all conditions fail.

Current observations and environment feedback always override this skill.