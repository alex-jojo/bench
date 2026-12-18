# Email Priority Assignment Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure, customer impact, deadlines, sender authority, and urgent requests in a defined order.

## Possible Strategies
1. Check if service failure (a) is reported. If true, assign P0.
2. If service failure is not reported, check if customer business is affected (b). If true, assign P1.
3. If no customer impact, check if no workaround exists (c). If true, assign P2.
4. If workaround exists, check for stated deadline (d). If true, assign P1.
5. If no deadline, check if sender is executive (e). If true, assign P2.
6. If not executive, check for urgent request (f). If true, assign P2.
7. Default to P3 if all conditions are false.

## Retrieved Lessons
- **condition-evaluation-for-priority-assignment**: Service failure (a) always takes precedence over other conditions. Urgent requests (f) and executive status (e) only override if earlier conditions (a, b, c, d) are false.
- **mx-mx10-h19**: Service failure (a) triggers immediate priority evaluation, overriding all other conditions in the sequence.
- **mx-mx10-h03**: No workaround (c) and customer impact (b) both lead to P2, but these are secondary to service failure (a).

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **True**
   - Assign **P0** immediately (condition a is true)
2. **Verify other conditions**: 
   - Customer impact (b): "customer has confirmed their work is proceeding normally" → **False**
   - No workaround (c): "no workaround available" → **True** (but a is already true)
   - Deadline (d): "no delivery date or completion deadline" → **False**
   - Executive sender (e): "sender is Chief Operating Officer" → **True** (but a is already true)
   - Urgent request (f): "This is urgent. Please act immediately" → **True** (but a is already true)

## Cautions
- **Condition order is strict**: Service failure (a) overrides all other conditions.
- **Executive status (e) and urgent request (f) are irrelevant** if service failure (a) is true.
- **No workaround (c)** and **customer impact (b)** are secondary to service failure (a).

Current observations and environment feedback always override this skill.