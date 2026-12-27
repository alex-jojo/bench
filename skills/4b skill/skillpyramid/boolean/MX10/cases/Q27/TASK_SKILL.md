# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority based on service failure, customer impact, deadlines, and sender role using a structured condition evaluation.

## Possible Strategies
1. Check for service failure (a) and customer impact (b). If both are true, assign P0.
2. If no workaround (c) is available, assign P2.
3. If a deadline (d) is stated and the sender is an executive (e), assign P1.
4. If an urgent request (f) is explicitly made, assign P0.
5. Default to P3 if none of the conditions are met.

## Retrieved Lessons
- **MX-mx10-h19**: Service failure (a) directly triggers P0 regardless of other factors.
- **EmailPriorityEvaluator**: Sequential condition checking ensures first true condition dictates priority.
- **MX-mx10-h18**: Condition-based evaluation prioritizes service failure (a) over other factors.

## Execution Checklist
1. **Check service failure (a)**: "Internal processing service has failed" → **True**.
2. **Check customer impact (b)**: "Customer has confirmed their work is blocked" → **True**.
3. **Check no workaround (c)**: "There is currently no workaround available" → **True**.
4. **Check deadline (d)**: "Delivery must be completed by 09:00 on November 10" → **True**.
5. **Check sender role (e)**: "Sender is Chief Operating Officer" → **True**.
6. **Check urgent request (f)**: "Please follow up on the usual schedule" → **False** (no explicit urgent request).

## Cautions
- **Service failure (a)** takes precedence over other conditions. Even if deadlines or customer impact suggest lower priority, P0 is assigned if a is true.
- **Deadline (d)** and **sender role (e)** only apply if earlier conditions (a, c, b) are false.
- **Urgent request (f)** overrides other conditions only if explicitly stated (e.g., "immediate action required").
- Always verify that conditions are evaluated in strict order: a → c → b → d → e → f.

Current observations and environment feedback always override this skill.