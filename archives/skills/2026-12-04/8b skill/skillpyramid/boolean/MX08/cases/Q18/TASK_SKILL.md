# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority as P0-P3 based on service failure, customer impact, deadlines, executive urgency, and urgent requests using organizational policy.

## Possible Strategies
1. Check for service failure (a) - highest priority (P0)
2. If no service failure, check for customer impact (b) with no workaround (c) - medium priority (P1)
3. If no service failure or customer impact, check for deadline (d), executive (e), or urgent request (f) - higher priority (P2)
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- Use ordered condition checking: service failure > customer impact > deadline/urgency
- Service failure (a) always takes precedence over other conditions for P0
- Deadline (d) only triggers if prior conditions fail
- Executive (e) and urgent (f) flags only influence priority if earlier conditions are false

## Execution Checklist
- Check if email reports service failure (a): "internal processing service has failed"
- Confirm customer business is affected (b): "customer has confirmed their work is blocked"
- Verify no workaround is available (c): "workaround is available" → false
- Identify stated deadline (d): "delivery must be completed by 09:00 on November 10"
- Check sender role (e): "Project Specialist" → not executive
- Detect explicit urgent request (f): "Please follow up on the usual schedule" → false

## Cautions
- Always evaluate conditions in strict order: a → (b AND c) → (d OR e OR f)
- Deadline (d) is secondary to service failures (a) and customer impact (b)
- Default to P3 only when all conditions (a, b, c, d, e, f) are false
- Executive status (e) and urgent requests (f) only influence priority when earlier conditions are false

Current observations and environment feedback always override this skill.