# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by checking conditions in order of urgency: service failure > customer impact > deadline > executive status > explicit urgency. Assign P0-P3 based on first true condition.

## Possible Strategies
1. Check if service failure (a) is reported
2. Verify if customer business is affected (b) and no workaround exists (c)
3. Confirm deadline (d), executive sender (e), or urgent request (f) if previous conditions are false
4. Default to P3 if all conditions are false

## Retrieved Lessons
- Use the ordered condition checking from evaluate-priority-conditions: 
  1. Service failure (a) → P0
  2. Customer impact (b) AND no workaround (c) → P1
  3. Deadline (d) OR executive (e) OR urgent request (f) → P2
  4. Default P3 if all false
- Maintain strict condition evaluation order from mx08-h08-priority-eval
- Ensure executive (e) and urgent (f) flags only influence priority when earlier conditions are false

## Execution Checklist
- Check if **service failure (a)** is reported: False
- Verify if **customer impact (b) AND no workaround (c)**: True (customer work blocked, no workaround)
- Confirm **deadline (d)**, **executive (e)**, or **urgent request (f)**: True (deadline, executive, urgent request)
- Default to **P3** if all conditions are false: Not applicable

## Cautions
- Conditions must be evaluated in exact order: a → b+c → d/e/f
- Default to P3 only if all conditions are false
- Ensure accurate parsing of email content for all six facts
- Executive status (e) and urgent requests (f) only influence priority if earlier conditions are false

Current observations and environment feedback always override this skill.