# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender urgency.

## Possible Strategies
1. Check for service failure (a) or no workaround (c) with customer impact (b) to trigger P0.
2. Identify deadlines (d) for P1.
3. Detect executive sender (e) or urgent request (f) for P2.
4. Default to P3 if no conditions apply.

## Retrieved Lessons
- **Condition 1 Priority**: (a AND b) OR c triggers P0. Service failure (a) alone with no workaround (c) meets this condition.
- **Deadline Override**: Deadline (d) alone triggers P1, but is overridden by P0/P2 conditions.
- **Urgency Check**: Urgent requests (f) trigger P2, but are overridden by P0 conditions.

## Execution Checklist
1. **Check Service Failure**: "internal processing service has failed" → **True** (a = true)
2. **Check Customer Impact**: "customer's work is unaffected" → **False** (b = false)
3. **Check Workaround**: "no workaround available" → **True** (c = true)
4. **Check Deadline**: "no delivery date or completion deadline" → **False** (d = false)
5. **Check Sender Role**: "Project Specialist" → **False** (e = false)
6. **Check Urgency**: "follow the usual schedule" → **False** (f = false)

**Priority Decision**: Condition 1 [(a AND b) OR c] is true → **P0**

## Cautions
- Service failure (a) with no workaround (c) always triggers P0 regardless of customer impact (b).
- Ensure no higher-priority conditions (a/c) are overlooked before evaluating deadlines (d) or urgency (f).
- Verify that "no workaround" (c) is explicitly stated in the email body.

Current observations and environment feedback always override this skill.