# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign email priority using a structured evaluation of sender role and condition triggers.

## Possible Strategies
1. Check if sender is an executive (e): 
   - If true → return P0
2. Else, evaluate conditions in order:
   - a (service failure): true → P0
   - b (customer affected): true → P1
   - c (no workaround): true → P2
3. If none of a, b, c are true → return P3

## Retrieved Lessons
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.

## Execution Checklist
- Check if sender is an executive (e): 
   - Sender role: Chief Operating Officer → **true**
- If sender is executive → **RETURN P0**
- Else:
   - Check condition a (service failure): "internal processing service has failed" → **true**
   - Condition a is true → **P0**
   - No need to evaluate subsequent conditions

## Cautions
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.
- Current observations and environment feedback always override this skill.