# Promotion Evaluation Condition Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's attributes by evaluating conditions in priority order.

## Possible Strategies
1. Check if the order was placed via app (c) and includes store-brand item (e). If true, apply "Double points".
2. If the first condition is false, check if subtotal ≥ CNY 200 (d) and placed on weekend (f). If true, apply "Free shipping".
3. If the first two conditions are false, check if it's a first order (a) and member status (b). If true, apply "CNY 20 off".
4. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **App + Store-Brand**: If the order was placed via app (c) and includes a store-brand item (e), apply "Double points" (od-od11-h18).
- **Store-Brand + Weekend**: If the order includes a store-brand item (e) and was placed on a weekend (f), apply "Free shipping" (od-od11-h07).
- **Default Fallback**: If none of the conditions are met, use "No promotion" as the default (od-od11-h13).

## Execution Checklist
- **Check Condition 1**: Is the order placed via app (c) and includes a store-brand item (e)? 
  - If **true**, select "Double points".
  - If **false**, proceed to Condition 2.
- **Check Condition 2**: Is the subtotal ≥ CNY 200 (d) and placed on a weekend (f)?
  - If **true**, select "Free shipping".
  - If **false**, proceed to Condition 3.
- **Check Condition 3**: Is it a first order (a) and the customer is a member (b)?
  - If **true**, select "CNY 20 off".
  - If **false**, select "No promotion" as the default.

## Cautions
- Conditions must be evaluated in the exact priority order specified.
- Ensure all six facts (a, b, c, d, e, f) are uniquely assigned to conditions.
- Feedback from the environment may override the selected promotion label.