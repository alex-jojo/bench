# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the priority of an email based on service failure, customer impact, workaround availability, deadline, sender role, and urgency request.

## Possible Strategies
1. Check if the email reports a service failure (a is true). If yes, assign P0.
2. If not, check if the customer's business is affected (b is true). If yes, assign P1.
3. If not, check if no workaround is available (c is true). If yes, assign P2.
4. If none of the above, use the default priority (P3).

## Retrieved Lessons
- **MX-mx04-h06**: Prioritize based on service failure (P0), customer impact (P1), no workaround (P2), or default (P3).
- **MX-mx04-h01**: Executive sender status (e is true) overrides other conditions, assigning P1.
- **MX-mx04-h10**: Customer impact (b is true) maps to P1 when sender is not an executive.
- **MX-mx04-h05**: Default priority (P3) applies when no urgent conditions are met.

## Execution Checklist
- **Check a (service failure)**: The email states the service is running normally → **false**.
- **Check b (customer impact)**: The customer's work is blocked → **true** → Assign **P1**.
- **Check c (no workaround)**: A workaround is available → **false**.
- **Check d (deadline)**: A deadline is mentioned but not part of the three conditions → **ignored**.
- **Check e (executive sender)**: Sender is COO → **true**, but b is already true → **ignored**.
- **Check f (urgent request)**: Sender asks to follow usual schedule → **false**.

## Cautions
- Conditions are evaluated in strict order (a → b → c). If b is true, priority is P1 regardless of other factors.
- Executive status (e) and deadlines (d) are not part of the three conditions but may influence the default priority.
- Always verify that the email content accurately reflects all relevant conditions.