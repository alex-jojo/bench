# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on sender role and condition triggers.

## Possible Strategies
1. Check if sender is an executive (e): 
   - If true → return P0
2. Else, evaluate conditions a (service failure), b (customer affected), c (no workaround) in order:
   - a → P0
   - b → P1
   - c → P2
3. If none apply → return P3

## Retrieved Lessons
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.

## Execution Checklist
- Check sender role (e): true → P0
- Else, evaluate:
  - a (service failure): false
  - b (customer affected): false
  - c (no workaround): false
- All conditions false → P3

## Cautions
- Executive role (e) takes precedence over all other conditions.
- Conditions a, b, c must be evaluated in strict order (a → b → c).
- Deadlines (d) and urgent requests (f) are not part of this skill's priority calculation.
- Current observations and environment feedback always override this skill.