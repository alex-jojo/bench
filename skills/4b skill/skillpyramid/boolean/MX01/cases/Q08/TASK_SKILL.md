# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on sender role and condition triggers.

## Possible Strategies
1. Check if sender is executive (e): 
   - If true → P0
2. Else, evaluate conditions in order:
   - a (service failure): true → P0
   - b (customer affected): true → P1
   - c (no workaround): true → P2
3. If none of a, b, c are true → P3

## Retrieved Lessons
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.

## Execution Checklist
- Check sender role (e): false
- Check condition a (service failure): false
- Check condition b (customer affected): true → P1
- Check condition c (no workaround): false
- Default: P3 (not applicable here)

## Cautions
- Current observations and environment feedback always override this skill.
- Ensure conditions are evaluated in order. Default applies only if all conditions are false.