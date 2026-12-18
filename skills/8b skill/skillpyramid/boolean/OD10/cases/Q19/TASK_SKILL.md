# Promotion Selector by Sequential Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for a customer's order by evaluating conditions in a specified sequence, selecting the first true condition or defaulting to "No promotion".

## Possible Strategies
Evaluate the three ordered conditions in sequence, using the first true condition to select the promotion. If all conditions are false, apply the default promotion.

## Retrieved Lessons
- Use sequential condition evaluation as outlined in od-od10-h02, od-od10-h03, and od-od10-h17.
- Prioritize conditions that combine membership status, app usage, and subtotal thresholds.
- Default to "No promotion" only if all conditions fail.

## Execution Checklist
1. **Check if (a AND b)**: This is the customer's first order and a member.  
   - If true, apply "Double points".
2. **Else check if (c AND d)**: Ordered via app and subtotal ≥ CNY 200.  
   - If true, apply "CNY 20 off".
3. **Else check if (f)**: Order placed on Saturday/Sunday.  
   - If true, apply "Free shipping".
4. **Default**: If all conditions fail, apply "No promotion".

## Cautions
- Conditions must be evaluated in the exact order specified.
- Ensure "Double points" is excluded if conditions (b AND c) are met but d/e/f fail.
- Verify "No promotion" is selected only when all conditions are false.
- Avoid overlapping fact usage; each condition must use distinct facts (a, b, c, d, e, f).

Current observations and environment feedback always override this skill.