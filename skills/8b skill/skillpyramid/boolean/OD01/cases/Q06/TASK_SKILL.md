# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the first true condition among the ordered conditions or the default.

## Possible Strategies
1. Check if the customer is a member (b) or the subtotal meets the CNY 200 threshold (d) first.
2. If those conditions are false, evaluate store-brand item (e), subtotal ≥ CNY 200 (d), or weekend order (f) in sequence.
3. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- Use the "CNY 20 off" promotion when membership (b) or subtotal (d) is true and evaluated first.
- If membership is false, check subtotal (d) next.
- If both are false, evaluate store-brand item (e), subtotal (d), or weekend order (f) in sequence.
- Default to "No promotion" if all conditions are false.

## Execution Checklist
- Check if `b` (membership) is true. If yes, apply "CNY 20 off".
- If `b` is false, check if `d` (subtotal ≥ CNY 200) is true. If yes, apply "CNY 20 off".
- If both `b` and `d` are false, check if `e` (store-brand item) is true. If yes, apply "CNY 20 off".
- If `e` is false, check if `f` (weekend order) is true. If yes, apply "CNY 20 off".
- If all conditions are false, default to "No promotion".

## Cautions
- Conditions must be evaluated in the specified order (b → d → e → f).
- "CNY 20 off" applies if any condition (b, d, e, f) is true and evaluated first.
- "No promotion" is selected only if all conditions are false.
- Ensure the order channel (c) and other facts are correctly interpreted.