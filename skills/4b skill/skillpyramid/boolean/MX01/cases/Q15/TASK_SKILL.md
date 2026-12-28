# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email urgency based on sender role and condition status, following a structured evaluation of service failures, customer impact, and executive requests.

## Possible Strategies
1. Check if sender is an executive (e): 
   - If true → Immediate P0 priority
2. Else, evaluate conditions in order:
   - a (service failure): true → P0
   - b (customer affected): true → P1
   - c (no workaround): true → P2
3. If none of a, b, c apply → Default to P3

## Retrieved Lessons
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.

## Execution Checklist
- Check sender role (e): true (Chief Operating Officer) → P0
- Confirm no conflicting conditions override (e is true)
- Verify that service failure (a) and customer impact (b) are not required for P0 in this case

## Cautions
- Executive role (e) takes precedence over all other conditions.
- Conditions a, b, c must be evaluated in the exact order specified.
- Deadlines (d) and urgent requests (f) do not influence priority in this skill.
- Current observations and environment feedback always override this skill.