# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, urgency, customer impact, and sender status.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P1.
3. If no service failure or customer impact, check for no workaround (c). If true, assign P2.
4. If none of the above, check for deadline (d) or urgent request (f). If true, assign P0.
5. If no deadline or urgent request, check if sender is executive (e). If true, assign P1.
6. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx04-h01**: Executive status (e) overrides other conditions, but only if e is explicitly true.
- **MX-mx04-h05**: Service failure (a) with no workaround (c) and executive sender (e) may override default priority.
- **MX-mx04-h06**: Service failure (a) directly maps to P0, while urgent request (f) and deadline (d) also map to P0.
- **MX-mx04-h10**: Service failure (a) and no workaround (c) map to P0/P1 based on sender status.
- **MX-mx04-h20**: Deadline (d) and urgent request (f) escalate priority to P0 when sender is not executive.

## Execution Checklist
- **Check a (service failure)**: "Internal processing service has failed" → **True** → Assign **P0**.
- **Check b (customer affected)**: "Customer's work is proceeding normally" → **False**.
- **Check c (no workaround)**: "No workaround available" → **True** → But a is already true, so P0 remains.
- **Check d (deadline)**: "Delivery must be completed by 09:00 on November 10" → **True** → P0 remains.
- **Check e (executive sender)**: "Project Specialist" → **False**.
- **Check f (urgent request)**: "This is urgent. Please act immediately" → **True** → P0 remains.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f).
- Deadlines (d) and urgent requests (f) only override other conditions if a, b, or c are false.
- Executive status (e) only applies if the sender is explicitly identified as an executive.
- The default (P3) applies only when none of the conditions (a-f) are true.
- Always prioritize the first true condition in the ordered list.