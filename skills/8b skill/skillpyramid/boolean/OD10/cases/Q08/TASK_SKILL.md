# Promotion Selection via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion by evaluating three ordered conditions in sequence and applying the first true condition's promotion. If all conditions are false, use the default promotion.

## Possible Strategies
1. Evaluate the first condition: Check if the customer has no prior orders (a) and is a member (b). If true, apply "CNY 20 off".
2. If the first condition is false, evaluate the second condition: Check if the order was placed through the app (c) and the subtotal meets CNY 200 (d). If true, apply "Double points".
3. If the second condition is false, evaluate the third condition: Check if the order includes a store-brand item (e) or was placed on a weekend (f). If true, apply "Free shipping".
4. If all conditions are false, apply the default promotion "No promotion".

## Retrieved Lessons
- **od-od10-h03**: Apply "CNY 20 off" when a (no prior orders) and b (member) are true.
- **od-od10-h13**: Use "Double points" for first-order app users (a and c).
- **od-od10-h16**: Apply "CNY 20 off" if the subtotal meets CNY 200 (d) first.
- **od-od10-h08**: Use "No promotion" if a, b, and c are all false.
- **od-od10-h02**: "Free shipping" applies if e (store-brand) and f (weekend) are true.
- **od10-h05**: Sequential evaluation prioritizes conditions (a AND b) OR c, then f, then (d AND e).

## Execution Checklist
- **Check Condition 1**: Is the customer's first order (a) and a member (b)?  
  - If **true**, apply **"CNY 20 off"**.
- **Check Condition 2**: Was the order placed via the app (c) and subtotal ≥ CNY 200 (d)?  
  - If **true**, apply **"Double points"**.
- **Check Condition 3**: Does the order include a store-brand item (e) or was it placed on a weekend (f)?  
  - If **true**, apply **"Free shipping"**.
- **Default**: If all conditions are false, apply **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in the exact order specified.  
- The default promotion "No promotion" applies only if all conditions fail.  
- Environmental feedback may override pre-defined condition mappings.  
- Avoid assuming condition order unless explicitly stated in the task structure.