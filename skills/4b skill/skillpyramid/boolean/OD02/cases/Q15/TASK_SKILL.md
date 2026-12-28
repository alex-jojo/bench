# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes and condition order.

## Possible Strategies
Evaluate three conditions in sequence: 
1. Check if the order includes a store-brand item (e). 
2. Check if the order was placed on Saturday/Sunday (f). 
3. Check if the subtotal is ≥ CNY 200 (d). 
Use the first true condition; if none are true, apply "No promotion".

## Retrieved Lessons
- **OD-od02-h14**: If d (subtotal ≥200) and e (store-brand item) are true, promotion is "Double points".
- **OD-od02-h11**: If e (store-brand item) is true, promotion is "Double points" (not "CNY 20 off").
- **OD-od02-h03**: Store-brand item (e) directly triggers "CNY 20 off", but feedback indicates "Double points" is correct when e is true.
- **OD-od02-h05**: Subtotal ≥200 (d) triggers "CNY 20 off", but feedback confirms "Double points" when e is true first.

## Execution Checklist
1. **Check condition e (store-brand item)**: 
   - If true → Apply "Double points".
   - If false → Proceed to next condition.
2. **Check condition f (Saturday/Sunday)**: 
   - If true → Apply "Free shipping".
   - If false → Proceed to next condition.
3. **Check condition d (subtotal ≥200)**: 
   - If true → Apply "CNY 20 off".
   - If false → Apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order. 
- Ambiguity in condition structure may require re-evaluation based on feedback.
- Store-brand item (e) consistently maps to "Double points" when true, overriding other conditions.
- Subtotal (d) and Saturday (f) may conflict with e, but e takes precedence if true.