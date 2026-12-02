# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions evaluated in sequence, using the first true condition or defaulting to "No promotion".

## Possible Strategies
Evaluate the three ordered conditions in sequence:
1. Check if (a AND e) is true (first order and store-brand item).
2. Check if (b AND f) is true (member and Saturday order).
3. Check if (c OR d) is true (app channel or subtotal ≥ CNY 200).

If none of the conditions are true, default to "No promotion".

## Retrieved Lessons
- **OD-od08-h16**: Confirm "No promotion" when all conditions are false (e.g., no store-brand item, weekday order, and subtotal < CNY 200).
- **OD-od08-h20**: "Double points" applies when (a AND b) is true (first order and member).
- **OD-od08-h09**: Prioritize (a) for "Double points" if true, but this instance has a = false.
- **OD-od08-h15**: When (b AND f) is true, the promotion depends on condition order; feedback rules out "Double points" here.
- **OD-od08-h07**: Store-brand items (e) and subtotal ≥ CNY 200 (d) may trigger promotions, but this instance has d = false.

## Execution Checklist
1. **Check (a AND e)**: 
   - a = false (prior orders = 2), e = true → condition false.
2. **Check (b AND f)**: 
   - b = true (member), f = true (Saturday) → condition true.
   - This triggers the promotion associated with (b AND f). Based on feedback, this is not "Double points".
3. **Check (c OR d)**: 
   - c = false (website), d = false (subtotal = 86) → condition false.
4. **Default**: If all conditions false, select "No promotion".

## Cautions
- Conditions may prioritize different combinations (e.g., (b AND f) might map to "Free shipping" or "CNY 20 off").
- Feedback rules out "Double points" for (b AND f) in this instance.
- Ensure condition order matches the task structure (a AND e, b AND f, c OR d).

Current observations and environment feedback always override this skill.