# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes and condition evaluation.

## Possible Strategies
Evaluate the three conditions in order of precedence. Each condition uses two distinct facts from the six available (a, b, c, d, e, f). The first true condition determines the promotion. If none are true, apply "No promotion".

## Retrieved Lessons
- **OD-od06-h16**: If the order is placed on Saturday (f) and the customer is a member (b), the promotion is "Free shipping".
- **OD-od06-h05**: If the customer is a member (b) and the subtotal is ≥ CNY 200 (d), the promotion is "Double points".
- **OD-od06-h01**: If all three conditions are false, the default is "Free shipping".

## Execution Checklist
1. **Check Condition 1**: (a and d) → False (a=false, d=false)
2. **Check Condition 2**: (f and b) → True (f=true, b=true) → Apply "Free shipping"
3. **Check Condition 3**: (c and e) → False (c=false, e=false)
4. **Default**: "No promotion" (if all conditions are false)

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- Verify condition syntax (AND/OR) and precedence.
- Environment feedback overrides the skill; adapt based on real-time results.