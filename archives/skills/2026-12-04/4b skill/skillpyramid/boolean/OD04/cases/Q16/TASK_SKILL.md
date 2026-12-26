# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the customer's first order status (a) is true. If so, apply "Double points".
2. If a is false, check if membership (b) and app usage (c) are both true. If so, apply "CNY 20 off".
3. If neither a nor (b and c) apply, check if the subtotal (d) meets the threshold. If so, apply "CNY 20 off".
4. If none of the above conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od04-h12**: "Double points" applies when a is true.
- **OD-od04-h11**: "Free shipping" applies when store-brand item (e) and weekend (f) are true.
- **OD-od04-h07**: "Free shipping" applies when store-brand item (e) and Saturday (f) are true.

## Execution Checklist
- **Check a (first order status)**: 
  - If true → "Double points".
  - If false → proceed to next condition.
- **Check b (membership) and c (app usage)**: 
  - If both true → "CNY 20 off".
  - If false → proceed to next condition.
- **Check d (subtotal ≥ CNY 200)**: 
  - If true → "CNY 20 off".
  - If false → proceed to next condition.
- **Default**: "No promotion".

## Cautions
- Conditions must be evaluated in strict order. 
- Ensure each fact (a, b, c, d, e, f) is used exactly once across conditions.
- Verify that "Free shipping" is only applied when store-brand item (e) and weekend (f) are true, or when e and Saturday are true.
- If "CNY 20 off" is incorrectly applied, check that the subtotal meets the threshold and no higher-priority conditions (like "Double points") apply.