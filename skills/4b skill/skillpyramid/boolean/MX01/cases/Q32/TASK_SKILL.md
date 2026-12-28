# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on sender role and condition evaluation for service failure scenarios.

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
- Check sender role (e): true (Chief Operating Officer) → P0
- No need to evaluate a, b, c as executive role overrides

## Cautions
- Executive role (e) always takes precedence over other conditions.
- Conditions a, b, c must be evaluated in strict order (a → b → c).
- Current observations and environment feedback always override this skill.