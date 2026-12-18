# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating order conditions in sequence, using the first true condition to select the promotion.

## Possible Strategies
1. **Check if the order is a first order (a)**: If true, apply the promotion associated with this condition.
2. **Check if the order includes a store-brand item (e) or was placed on Saturday (f)**: If true, apply the promotion associated with this condition.
3. **Check if the subtotal meets the threshold (d)**: If true, apply the promotion associated with this condition.
4. **Default to "No promotion"** if all conditions are false.

## Retrieved Lessons
- **OD-od07-h10**: If the order is a first order (a), the promotion is "Double points".
- **OD-od07-h09**: If the order is placed on Saturday (f), the promotion is "CNY 20 off".
- **OD-od07-h14**: If the order includes a store-brand item (e) or was placed on Saturday (f), the promotion is "Free shipping".
- **OD-od07-h02**: If the subtotal meets the threshold (d), the promotion is "CNY 20 off".

## Execution Checklist
1. **Check if the order is a first order (a)**: 
   - If true, select "Double points".
2. **If the first condition is false, check if the order includes a store-brand item (e) or was placed on Saturday (f)**:
   - If true, select "Free shipping" (if e) or "CNY 20 off" (if f).
3. **If the first two conditions are false, check if the subtotal meets the threshold (d)**:
   - If true, select "CNY 20 off".
4. **If all conditions are false, default to "No promotion"**.

## Cautions
- Conditions must be evaluated in strict order. The first true condition determines the promotion.
- Conflicting signals from different conditions may require re-evaluation if the order of conditions is unclear.
- Ensure that all facts (a, b, c, d, e, f) are correctly mapped to the conditions as per the task structure.

Current observations and environment feedback always override this skill.