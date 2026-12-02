# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority by checking conditions in order: service failure, customer impact with no workaround, deadline/executive/urgent request, and default to P3 if all are false.

## Possible Strategies
1. Check for service failure (a) - if true, assign P0
2. If no service failure, check if customer impact (b) and no workaround (c) - if true, assign P1
3. If neither, check for deadline (d), executive (e), or urgent request (f) - if true, assign P2
4. If all false, default to P3

## Retrieved Lessons
- Use ordered condition evaluation from evaluate-priority-conditions
- Prioritize service failure (a) over all other conditions
- Treat deadline (d) as secondary to service failure (a) and customer impact (b)
- Executive (e) and urgent (f) flags only influence priority when earlier conditions are false

## Execution Checklist
- Check if service failure (a) is true → P0
- If false, check if customer impact (b) AND no workaround (c) → P1
- If false, check if deadline (d) OR executive (e) OR urgent request (f) → P2
- If all false, default to P3

Current observations and environment feedback always override this skill.