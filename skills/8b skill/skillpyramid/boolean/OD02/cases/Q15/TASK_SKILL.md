# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's conditions evaluated in a specific sequence.

## Possible Strategies
Evaluate conditions in the order: d (subtotal ≥ CNY 200) > e (store-brand item) > f (weekend). Apply the promotion associated with the first true condition. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **od-od02-h09**: "Double points" requires app channel (c) and subtotal ≥200 (d) to be true. Since the order was placed via website (c is false), this condition is not met.
- **od-od02-h12**: "Free shipping" applies to weekend orders (f), but only if higher-priority conditions (d/e) are false. Here, d is true, so this condition is not triggered.
- **od-od02-h17**: "CNY 20 off" applies when e (store-brand item) is true. However, since d is checked first and is true, this condition is overridden.

## Execution Checklist
1. **Check d (subtotal ≥ CNY 200)**: The subtotal is 218, which meets this condition. Apply "CNY 20 off".
2. **If d is false, check e (store-brand item)**: If true, apply "CNY 20 off".
3. **If e is false, check f (weekend)**: If true, apply "Free shipping".
4. **If all conditions are false, apply "No promotion"**.

## Cautions
- Conditions must be evaluated in the exact order: d > e > f.
- "CNY 20 off" takes precedence over "Free shipping" if d is true.
- Ensure all six facts are available for accurate evaluation.
- "Free shipping" is explicitly ruled out by feedback if higher-priority conditions are met.

Current observations and environment feedback always override this skill.