# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and sender role using ordered condition checks.

## Possible Strategies
1. Evaluate conditions in strict order: 
   - First check if (service failure OR business impact) OR (no workaround AND deadline)
   - If true, assign P0
   - If false, check if sender is executive (e), assign P2
   - If false, check if urgent action (f) is requested, assign P1
   - If all false, assign P3

## Retrieved Lessons
- **Condition 1** takes precedence: (a OR b) OR (c AND d) triggers P0
- **Executive sender (e)** and **urgent request (f)** only apply if earlier conditions are false
- **Deadline (d)** is critical when combined with no workaround (c) for P0
- **Default (P3)** applies if no conditions are met

## Execution Checklist
1. **Check for service failure (a) or business impact (b)**:
   - If true, assign **P0**
2. **If condition 1 is false, check sender role (e)**:
   - If true, assign **P2**
3. **If condition 2 is false, check for urgent request (f)**:
   - If true, assign **P1**
4. **If all conditions are false, assign P3**

## Cautions
- Conditions must be evaluated in strict order (a → b/c/d → e/f)
- Deadline (d) is only critical when combined with no workaround (c)
- Executive status (e) and urgent request (f) do not override earlier conditions
- Always verify the first true condition determines priority

Current observations and environment feedback always override this skill.