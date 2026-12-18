# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's conditions and their evaluation order.

## Possible Strategies
1. **Identify True Conditions**: Check which of the six facts (a, b, c, d, e, f) are true in the current order.
2. **Evaluate Conditions in Order**: Apply the first true condition from the ordered list of three conditions.
3. **Map to Promotion**: Use the mapped promotion for the first true condition. If all conditions are false, use the default.

## Retrieved Lessons
- **OD-od06-h02**: If a member (b) and subtotal ≥200 (d) are true, the promotion is likely "Double points" or "Free shipping" depending on condition priority.
- **OD-od06-h14**: If the only true condition is a store-brand item (e), the promotion is "Free shipping".
- **OD-od06-h15**: If multiple conditions (d, e, f) are true, the promotion depends on evaluation order. "CNY 20 off" is ruled out.
- **OD-od06-h11**: If a customer is a first-time order (a) and a member (b), the promotion is "Double points".

## Execution Checklist
1. **Check Membership (b)**: The customer is a member (true).
2. **Check Subtotal (d)**: Subtotal is ≥200 (true).
3. **Check Store-Brand Item (e)**: Includes a store-brand item (true).
4. **Check Weekend (f)**: Ordered on Saturday (true).
5. **Determine Condition Order**: 
   - If the first condition is (b AND d), apply "Double points".
   - If the first condition is (e OR f), apply "Free shipping".
6. **Map to Promotion**: 
   - If (e OR f) is evaluated first, select "Free shipping".
   - If (b AND d) is evaluated first, select "Double points".
7. **Default**: If all conditions are false, apply "No promotion" (but this is ruled out here).

## Cautions
- **Condition Order Uncertainty**: The exact evaluation order of conditions is unknown, leading to ambiguity between "Double points" and "Free shipping".
- **Feedback Limitations**: Incorrect feedback for "No promotion" and "CNY 20 off" narrows the options but does not confirm the exact condition order.
- **Store Policies**: "Free shipping" is more likely for store-brand items (e), but "Double points" could apply if (b AND d) is prioritized.

Current observations and environment feedback always override this skill.