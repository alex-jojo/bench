# Email Priority Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign email priority (P0-P3) by evaluating service failure, customer impact, workaround availability, deadlines, sender role, and urgency requests in a defined order.

## Possible Strategies
1. Check if service failure (a) is reported. If true, assign P0.
2. If a is false, check if customer business is affected (b). If true, assign P1.
3. If b is false, check if no workaround exists (c). If true, assign P2.
4. If c is false, check if a deadline (d) is stated. If true, assign P1.
5. If d is false, check if sender is executive (e). If true, assign P2.
6. If e is false, check if urgent action is requested (f). If true, assign P2.
7. If all conditions are false, default to P3.

## Retrieved Lessons
- **condition-evaluation-for-priority-assignment**: Use strict condition evaluation order (a → b → c → d → e → f) with priority mapping.
- **mx-mx10-h11**: P0 is assigned when both service failure (a) and customer impact (b) are confirmed.
- **mx-mx10-h01**: P3 is assigned when service failure (a), customer impact (b), and workaround (c) are all false.
- **mx-mx10-h13**: P1 is assigned for service failure (a) with customer impact (b) and available workaround (c is false).
- **mx-mx10-h03**: P2 is assigned when customer impact (b) or no workaround (c) is present.
- **mx-mx10-h02**: Deadline (d) and urgency (f) only override if earlier conditions are false.

## Execution Checklist
1. **Check service failure (a)**: The email states "internal processing service has failed and has not yet recovered" → **a = true**.
2. **Evaluate priority**: Since **a = true**, assign **P0** immediately (per condition evaluation order).
3. **Confirm no overrides**: No other conditions (b, c, d, e, f) are true to override P0.

## Cautions
- **Strict order**: Conditions must be evaluated in sequence (a → b → c → d → e → f).
- **Default to P3**: Only apply if all conditions (a-f) are false.
- **Avoid assumptions**: Do not infer customer impact (b) or workaround (c) unless explicitly stated.

Current observations and environment feedback always override this skill.