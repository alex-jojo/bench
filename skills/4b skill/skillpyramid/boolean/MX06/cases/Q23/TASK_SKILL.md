# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, deadlines, and sender role, following the organization's policy.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If c is false, check for a deadline (d). If true, assign P2.
5. If d is false, check if the sender is an executive (e). If true, assign P2.
6. If e is false, check for an explicit urgent request (f). If true, assign P2.
7. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx06-h14**: Service failure (a) takes precedence over other factors. If a is true, priority is P0.
- **MX-mx06-h10**: Deadline (d) and urgent request (f) are only considered if earlier conditions (a, b, c) are false.
- **MX-mx06-h20**: Customer impact (b) and deadline (d) are checked after a, but a overrides them if true.

## Execution Checklist
- **Check condition a (service failure)**: Is the email reporting a service failure? If yes → P0.
- **Check condition b (customer affected)**: Is the customer's business impacted? If yes → P1.
- **Check condition c (no workaround)**: Is there no available workaround? If yes → P2.
- **Check condition d (deadline)**: Is there a stated deadline? If yes → P2.
- **Check condition e (executive sender)**: Is the sender an executive? If yes → P2.
- **Check condition f (urgent request)**: Does the sender explicitly ask for urgent action? If yes → P2.
- **Default**: If none of the above, assign P3.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f). Earlier conditions override later ones.
- Deadlines (d) and executive status (e) only matter if earlier conditions (a, b, c) are false.
- Explicit urgent requests (f) are only relevant if a, b, c, d, e are false.
- The email's content must be parsed for exact matches to conditions (e.g., "urgent" or "deadline" must be explicitly stated).
- The sender's role (executive) is only a secondary factor if a, b, c, d are false.