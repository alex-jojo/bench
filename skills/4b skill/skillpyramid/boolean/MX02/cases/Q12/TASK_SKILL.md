# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on conditions related to service failures, customer impact, workarounds, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email against the three ordered conditions (a, b, c) and default. Conditions are checked in sequence. If none apply, use the default. The priority is determined by the first true condition.

## Retrieved Lessons
- **MX-mx02-h20**: Urgency and deadline override other factors. If the sender explicitly requests urgent action (f), the priority is P0.
- **MX-mx02-h10**: A stated deadline (d) triggers P0. The sender's urgent request (f) is not part of the three conditions but may influence the default.
- **MX-mx02-h08**: Service failure (a) does not independently elevate priority if the customer is unaffected (b is false). The default (P2) applies when a is true but b is false and c is true.

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure (a is true).
2. **Check if customer's business is affected (b)**: The customer's business is unaffected (b is false).
3. **Check if no workaround is available (c)**: No workaround is available (c is true).
4. **Check if deadline is stated (d)**: A deadline of November 10 at 09:00 is stated (d is true).
5. **Check if sender is an executive (e)**: The sender is a Chief Operating Officer (e is true).
6. **Check if sender explicitly asks for urgent action (f)**: The sender explicitly requests urgent action (f is true).

## Cautions
- Conditions are evaluated in order. If multiple conditions apply, the first true one takes precedence.
- The default (P3) is used only if none of the three conditions (a, b, c) are true.
- Urgent requests (f) and deadlines (d) may influence the default but are not part of the three conditions.
- Ensure the email's content is fully parsed to identify all relevant facts.