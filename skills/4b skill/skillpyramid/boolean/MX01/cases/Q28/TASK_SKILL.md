# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign email priority using a structured evaluation of sender role and condition triggers.

## Possible Strategies
1. Check if sender is an executive (e): If true → P0
2. Else, evaluate conditions in order: a (service failure) → b (customer affected) → c (no workaround)
3. If none of a, b, c are true → P3

## Retrieved Lessons
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation.

## Execution Checklist
- **Sender role (e):** False (Project Specialist)
- **Condition a (service failure):** True (internal processing service failed)
- **Condition b (customer affected):** False (customer's work is unaffected)
- **Condition c (no workaround):** False (workaround is available)
- **Condition d (deadline):** False (no agreed delivery date)
- **Condition f (urgent request):** False (asked to follow usual schedule)

## Cautions
- Always prioritize service failure (a) over customer impact (b) when both are true.
- Executive role (e) overrides all other conditions.
- Current observations and environment feedback always override this skill.