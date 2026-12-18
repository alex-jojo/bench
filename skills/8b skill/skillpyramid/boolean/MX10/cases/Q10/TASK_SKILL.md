# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating service failure, customer impact, workaround availability, deadlines, executive sender status, and urgent requests in a defined order.

## Possible Strategies
1. Check if service failure (a) is reported. If true, assign P0.
2. If a is false, check if customer business is affected (b). If true, assign P1.
3. If b is false, check if no workaround exists (c). If true, assign P2.
4. If c is false, check if a deadline (d) is stated. If true, assign P1.
5. If d is false, check if sender is executive (e). If true, assign P2.
6. If e is false, check if urgent action is requested (f). If true, assign P2.
7. If all conditions are false, default to P3.

## Retrieved Lessons
- **condition-evaluation-for-priority-assignment**: Implements strict condition evaluation order (a → b → c → d → e → f) with clear priority mapping.
- **mx-mx10-h03**: Confirms P2 assignment when customer impact (b) or no workaround (c) is true.
- **mx-mx10-h11**: Validates P0 assignment when both service failure (a) and customer impact (b) are confirmed.
- **mx-mx10-h01**: Establishes P3 as default when a, b, and c conditions are false.
- **mx-mx10-h13**: Demonstrates P1 assignment for service failure (a) with customer impact (b) and available workaround (c is false).

## Execution Checklist
1. **Check service failure (a)**: "internal processing service is running normally" → **false**.
2. **Check customer impact (b)**: "customer has confirmed their work is blocked" → **true**. Assign **P1** immediately.
3. **Skip remaining conditions**: Since customer impact (b) is true, subsequent checks for deadline (d), executive sender (e), and urgent request (f) are irrelevant.

## Cautions
- **Condition precedence**: Service failure (a) and customer impact (b) override all other factors.
- **Urgent request (f)**: Only applies if earlier conditions (a, b, c, d) are false.
- **Executive sender (e)**: Only applies if earlier conditions (a, b, c, d) are false.
- **Deadline (d)**: Only applies if earlier conditions (a, b, c) are false.
- **No workaround (c)**: Only applies if earlier conditions (a, b) are false.
- **Default (P3)**: Only applies if all conditions (a, b, c, d, e, f) are false.

Current observations and environment feedback always override this skill.