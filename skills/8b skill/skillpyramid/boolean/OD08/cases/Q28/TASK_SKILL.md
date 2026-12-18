# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition evaluated in order, or use the default "No promotion" if all conditions are false.

## Possible Strategies
1. Evaluate conditions in the specified order.
2. Use the first true condition to determine the promotion.
3. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **OD-od08-h17**: "Double points" is invalid; correct label must be among remaining options.
- **OD-od08-h02**: Conditions involving app (c) and subtotal (d) are relevant.
- **OD-od08-h07**: Store-brand item (e) and subtotal (d) are key factors, with d likely triggering "CNY 20 off".
- **OD-od08-h11**: All six facts are true, but conditions are prioritized to determine the first true one.

## Execution Checklist
1. **Check condition order**: Evaluate conditions in the specified sequence.
2. **Identify true conditions**:
   - If **c (app)** is true and **d (subtotal ≥200)** is true, prioritize "CNY 20 off".
   - If **e (store-brand item)** is true and **f (Saturday)** is true, consider "Free shipping".
3. **Select first true condition**: Use the promotion linked to the first true condition.
4. **Default to "No promotion"**: Only if all conditions are false.

## Cautions
- Conditions may use different fact combinations; ensure evaluation order matches the problem's structure.
- Feedback rules out specific labels but doesn't confirm others; avoid overfitting to prior examples.
- Prioritize conditions involving subtotal thresholds (d) over store-brand items (e) or weekend orders (f) unless evidence contradicts.

Current observations and environment feedback always override this skill.