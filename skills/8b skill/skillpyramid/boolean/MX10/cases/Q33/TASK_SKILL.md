# Email Priority Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails based on service failure, customer impact, urgent requests, and organizational policies.

## Possible Strategies
1. Check if service failure (a) and customer impact (b) are confirmed. If true, assign **P0**.
2. If service failure is confirmed but customer impact is not, evaluate urgency (f) or deadline (d) for **P1**.
3. If no workaround (c) exists or a deadline (d) is stated, assign **P2**.
4. If sender is an executive (e) and no earlier conditions apply, assign **P2**.
5. If all conditions are false, default to **P3**.

## Retrieved Lessons
- **Condition-evaluation-for-priority-assignment**: Service failure (a) takes precedence over all other conditions. If a is true, priority is P0 regardless of other factors.
- **MX-mx10-h11**: Confirmed service failure (a) and customer impact (b) together mandate **P0**.
- **MX-mx10-h03**: Customer impact (b) or no workaround (c) alone would trigger **P2**, but these are overridden by a service failure (a).
- **MX-mx10-h19**: Service failure (a) always overrides other conditions in the evaluation sequence.

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **True**.
2. **Check customer impact (b)**: "customer work is blocked" → **True**.
3. **Check urgent request (f)**: "This is urgent. Please act immediately" → **True**, but overridden by a.
4. **Check deadline (d)**: "no delivery date or completion deadline" → **False**.
5. **Check executive sender (e)**: "Chief Operating Officer" → **True**, but overridden by a.
6. **Check no workaround (c)**: "no workaround available" → **True**, but overridden by a.

## Cautions
- **Service failure (a)** always takes precedence over other conditions, including urgent requests (f) and executive status (e).
- **Customer impact (b)** and **no workaround (c)** are secondary conditions that only apply if a is false.
- **Deadline (d)** and **urgent request (f)** only affect priority if earlier conditions (a, b, c) are false.

Current observations and environment feedback always override this skill.