# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If none of the above, check for deadlines (d), executive sender (e), or urgent request (f). If any are true, assign P2.
5. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx06-h14**: Service failure (a) → P0.
- **MX-mx06-h20**: Deadline (d) and urgent request (f) → P0.
- **MX-mx06-h04**: Customer impact (b) and deadline (d) → P1.

## Execution Checklist
- **a (Service failure)**: Is the email reporting a service failure? **False** (service is running normally).
- **b (Customer affected)**: Is the customer's business affected? **True** (work is blocked).
- **c (No workaround)**: Is no workaround available? **False** (workaround is available).
- **d (Deadline)**: Is a deadline stated? **False** (no agreed date).
- **e (Executive sender)**: Is the sender an executive? **True** (Chief Operating Officer).
- **f (Urgent request)**: Is there an explicit urgent request? **False** (requests usual schedule).

## Cautions
- Conditions are evaluated in order. Prioritize the first true condition.
- Ambiguous cases may require additional context or feedback.
- Executive sender (e) and urgent request (f) only override if they are the first true condition after a, b, c.