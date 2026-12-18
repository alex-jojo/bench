# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on the order's facts using sequential condition evaluation.

## Possible Strategies
1. Evaluate conditions in order: app (c), subtotal ≥200 (d), store-brand (e) and Saturday (f).
2. Apply the first true condition's promotion.
3. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- **od-11-h08**: Apply "CNY 20 off" if app (c) or subtotal ≥200 (d) is the first true condition.
- **od-11-h07**: Handle "CNY 20 off" for Saturday (f) orders with store-brand (e) items, but only after ruling out invalid feedback.
- **od-od11-h01**: Prioritize app (c) and store-brand (e) for membership-based promotions.

## Execution Checklist
1. **Check app (c)**: The order was placed via the app (true).
   - If true, apply "CNY 20 off".
2. **Check subtotal ≥200 (d)**: The subtotal is 218 CNY (true).
   - If true, apply "CNY 20 off".
3. **Check store-brand (e) and Saturday (f)**: The order includes a store-brand item and was placed on Saturday (both true).
   - If true, apply "CNY 20 off".
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Assumes conditions are ordered as [c, d, e, f]. Verify evaluation sequence if different.
- Feedback indicating "CNY 20 off" is incorrect must be explicitly handled.
- Ensure all six facts (a-f) are used exactly once across conditions.

Current observations and environment feedback always override this skill.