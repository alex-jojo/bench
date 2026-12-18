# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails based on organizational policy by evaluating service failure, customer impact, deadlines, sender role, and urgent requests in sequence.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) first
2. Evaluate deadline (d) if earlier conditions are false
3. Consider executive sender (e) and urgent request (f) only if all prior conditions are false

## Retrieved Lessons
- When service failure (a) and customer impact (b) are both confirmed, assign P0 (mx-mx10-h11)
- Use strict condition evaluation order (a → b → c → d → e → f) for priority determination (condition-evaluation-for-priority-assignment)
- Default to P3 when no conditions are met (mx-mx10-h01)

## Execution Checklist
- Check if service failure (a) is reported: "internal processing service is running normally" → false
- Check if customer business is affected (b): "customer's work is proceeding normally" → false
- Check if no workaround exists (c): "workaround is available" → false
- Check if deadline (d) is stated: "delivery must be completed by 09:00 on November 10" → true
- Check if sender is executive (e): "Chief Operating Officer" → true (but d is true first)
- Check if urgent action is requested (f): "follow up on the usual schedule" → false

Assign priority based on first true condition: deadline (d) → P1

## Cautions
- Deadline (d) takes precedence over executive status (e) when both are true
- "Follow usual schedule" explicitly negates urgent request (f)
- Workaround availability (c) is confirmed, so it doesn't affect priority
- Service normality (a) and customer unaffected (b) are explicitly stated

Current observations and environment feedback always override this skill.