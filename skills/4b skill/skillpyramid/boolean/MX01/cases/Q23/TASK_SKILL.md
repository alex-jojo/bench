# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on sender role, service failure, customer impact, and urgent action flags.

## Possible Strategies
1. Check if sender is executive (e): if true → P0
2. Else, evaluate conditions in order: a (service failure) → P0, b (customer affected) → P1, c (no workaround) → P2
3. If none apply → P3

## Retrieved Lessons
- Executive role (e) always overrides other conditions
- Service failure (a) takes precedence over customer impact (b)
- No workaround (c) is a lower priority than service failure (a)
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill

## Execution Checklist
1. Check sender role (e): 
   - If "Project Specialist" → not executive (e = false)
2. Evaluate conditions in order:
   - a = service failure? "internal processing service has failed" → true
   - b = customer affected? "customer has confirmed work blocked" → true
   - c = no workaround? "no workaround available" → true
3. Since a is true, assign P0
   - Service failure (a) takes precedence over customer impact (b) and no workaround (c)

## Cautions
- Executive role (e) overrides all other conditions
- Conditions a, b, c must be evaluated in strict order
- Deadlines (d) and urgent requests (f) are not part of the priority calculation
- Current observations and environment feedback always override this skill