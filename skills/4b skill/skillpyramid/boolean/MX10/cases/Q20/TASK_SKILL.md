# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a sequence-based condition check to assign a priority level (P0/P1/P2/P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check for no workaround (c). If true, assign P2.
3. If c is false, check if customer business is affected (b). If true, assign P1.
4. If b is false, check for deadlines (d). If true, assign P0.
5. If d is false, check if sender is executive (e). If true, assign P2.
6. If e is false, check for urgent requests (f). If true, assign P0.
7. Default to P3 if none of the conditions are met.

## Retrieved Lessons
- **EmailPriorityEvaluator**: Uses a strict condition order (a → c → b → d → e → f) to assign priorities.
- **MX-mx10-h19**: Prioritizes P0 if service failure (a) is explicitly stated, overriding other factors.
- **MX-mx10-h06**: Combines service failure (a) and customer impact (b) to trigger P0.
- **MX-mx10-h18**: Uses a standardized evaluator for service failure and customer impact scenarios.

## Execution Checklist
1. **Check condition a (service failure)**: "internal processing service has failed" → **True** → Assign **P0**.
2. **Verify no workaround (c)**: "workaround is available" → **False** → Skip.
3. **Check customer impact (b)**: "customer's work is blocked" → **True** → Skip (a is already true).
4. **Check deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True** → Skip (a is already true).
5. **Check sender role (e)**: "Project Specialist" → **False** → Skip.
6. **Check urgent request (f)**: "This is urgent. Please act immediately..." → **True** → Skip (a is already true).

## Cautions
- Conditions must be evaluated in strict order (a → c → b → d → e → f).
- If service failure (a) is explicitly stated, priority is automatically set to **P0**.
- Deadlines (d) and urgent requests (f) only override priority if a, c, b, or e are false.
- Default (P3) applies only when none of the conditions are met.

Current observations and environment feedback always override this skill.