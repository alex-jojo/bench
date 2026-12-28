# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition.

## Possible Strategies
1. Check for service failure (a): If true, assign P0.
2. Else check deadline (d): If true, assign P0.
3. Else check no workaround (c): If true, assign P2.
4. Else check customer impact (b): If true, assign P1.
5. Else check executive sender (e) or urgent request (f): If true, assign P0 or P3.
6. Default: Assign P3 if none of the above apply.

## Retrieved Lessons
- **Service failure (a)**: Immediate priority (P0) if confirmed.
- **No workaround (c)**: Assign P2 if no solution exists.
- **Customer impact (b)**: Assign P1 if business is blocked.
- **Executive sender (e)**: Only relevant if no higher-priority conditions apply.
- **Urgent request (f)**: Only relevant if no higher-priority conditions apply.

## Execution Checklist
- **Check service failure (a)**: "Internal processing service has failed" → **True**.
- **Check deadline (d)**: "No agreed deadline" → **False**.
- **Check no workaround (c)**: "No workaround available" → **True**.
- **Check customer impact (b)**: "Customer's work is blocked" → **True**.
- **Check executive sender (e)**: "Sender is Chief Operating Officer" → **True**.
- **Check urgent request (f)**: "Follow up on usual schedule" → **False**.

**Priority Assignment**: 
- a is true → **P0** (service failure takes precedence over other conditions).

## Cautions
- Conditions are evaluated in strict order: a > d > c > b > e/f.
- Deadlines (d) override other factors if stated explicitly.
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.
- Current observations and environment feedback always override this skill.