# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, and urgency factors.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If none of the above, use the default priority (P3).

## Retrieved Lessons
- **MX-mx04-h01**: Executive status (e) overrides other conditions, but in this case, the sender is not an executive.
- **MX-mx04-h06**: Customer impact (b) and no workaround (c) are evaluated in order. Since customer impact (b) is true, P1 is assigned.
- **MX-mx04-h10**: Service failure (a) and customer impact (b) are evaluated, but service failure is false here.
- **MX-mx04-h05**: Service failure and no workaround with executive status lead to P3, but this case does not involve an executive.

## Execution Checklist
- **Check a (service failure)**: The email states the service is running normally → **False**.
- **Check b (customer's business is affected)**: The customer's work is blocked → **True**. Assign **P1**.
- **Check c (no workaround available)**: The email states no workaround is available → **True**, but **b** takes precedence.
- **Check d (deadline)**: No deadline mentioned → **False**.
- **Check e (executive sender)**: Sender is a Project Specialist → **False**.
- **Check f (urgent action requested)**: "This is urgent. Please act immediately." → **True**, but not part of the three conditions.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f). 
- Urgent action (f) is not part of the three conditions but may influence the outcome if other conditions are met.
- Ensure the sender's role is correctly identified to apply executive status (e) if relevant.
- Default priority (P3) applies only when none of the conditions (a, b, c) are true.