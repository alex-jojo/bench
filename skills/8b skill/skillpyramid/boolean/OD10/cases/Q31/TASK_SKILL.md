# Promotion Selector by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion by sequentially evaluating conditions based on order attributes, applying the first true condition, and defaulting to "No promotion" if none are met.

## Possible Strategies
1. Check if the order meets the first condition (first order + app placement) → "Double points".
2. If not, check if the order meets the second condition (store-brand item or weekend order) → "Free shipping".
3. If not, check if the order meets the third condition (member status + subtotal ≥ CNY 200) → "CNY 20 off".
4. If none of the conditions are met, apply the default promotion "No promotion".

## Retrieved Lessons
- **od-od10-h03**: Use store-brand item (e) and subtotal ≥ CNY 200 (d) for "CNY 20 off".
- **od-od10-h02**: Use store-brand item (e) or weekend order (f) for promotion evaluation.
- **od-od10-h17**: Default to "No promotion" if conditions (b AND c) are met but d/e/f fail.
- **od-od10-h13**: First condition (a AND c) triggers "Double points".

## Execution Checklist
1. **Check Condition 1**: Is the order a first-time app order (a = true and c = true)?  
   - If **yes**, apply "Double points" and stop evaluation.
2. **Check Condition 2**: Does the order include a store-brand item (e = true) or was it placed on a weekend (f = true)?  
   - If **yes**, apply "Free shipping" and stop evaluation.
3. **Check Condition 3**: Is the customer a member (b = true) and the subtotal ≥ CNY 200 (d = true)?  
   - If **yes**, apply "CNY 20 off" and stop evaluation.
4. **Default**: If none of the conditions are met, apply "No promotion".

## Cautions
- Conditions must be evaluated in the specified order; earlier conditions override later ones.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- "Double points" is only applicable if the first condition is met, regardless of other attributes.
- The default "No promotion" is only used if all conditions fail.

Current observations and environment feedback always override this skill.