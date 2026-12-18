# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and urgency factors as defined by organizational policy.

## Possible Strategies
1. Check for service failure (a) or business impact (b) or (no workaround + deadline) to trigger P0
2. Check executive sender (e) with deadline (d) for P1
3. Check explicit urgent request (f) for P2
4. Default to P3 if no conditions apply

## Retrieved Lessons
- Service failures (a) always override other factors for P0
- Business impact (b) with or without workaround (c) activates P0
- Deadlines (d) only trigger P0 when combined with no workaround (c)
- Executive urgency (e) and explicit requests (f) are secondary to service failure (a)

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **True**
2. **Check business impact (b)**: "customer's work is blocked" → **True**
3. **Check no workaround (c)**: "workaround is available" → **False**
4. **Check deadline (d)**: "no delivery date or completion deadline" → **False**
5. **Check executive sender (e)**: "Chief Operating Officer" → **True**
6. **Check urgent request (f)**: "This is urgent. Please act immediately" → **True**

**Priority Decision**: Condition 1 [(a OR b) OR (c AND d)] is true due to service failure (a) → **P0**

## Cautions
- Always prioritize service failures (a) over other conditions
- Verify that "workaround available" (c) is explicitly stated
- Executive urgency (e) and deadlines (d) are only considered if earlier conditions are false
- Ensure no ambiguous phrasing about service failure or business impact

Current observations and environment feedback always override this skill.