# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email based on service failure, customer impact, workaround availability, executive sender status, and urgent requests.

## Possible Strategies
Evaluate the email against three conditions in order: (1) service failure with no customer impact and no deadline, (2) no workaround and no deadline, (3) executive sender with urgent request. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx04-h05**: When a service failure is reported (a), customer is unaffected (b), no workaround is available (c), and the sender is an executive (e), but the email asks to follow the usual schedule (f), the priority defaults to P3.
- **MX-mx04-h01**: When the sender is an executive (e), and no other urgent conditions are present, the priority is P1.
- **MX-mx04-h10**: When a service failure (a) or customer impact (b) is true, and the sender is an executive (e), the priority is P1.

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure (a is true).
2. **Check if customer is unaffected (b)**: The customer's business is unaffected (b is false).
3. **Check for deadline (d)**: No deadline is mentioned (d is false).
4. **Check for no workaround (c)**: No workaround is available (c is true).
5. **Check if sender is executive (e)**: The sender is a Project Specialist, not an executive (e is false).
6. **Check for urgent request (f)**: The sender requests to follow the usual schedule (f is false).

Apply conditions in sequence:
- **Condition 1**: Service failure (a) is true, customer is unaffected (b is false), and no deadline (d is false). This condition is true.
- **Condition 2**: No workaround (c) is true, but deadline (d) is false. This condition is also true, but since Condition 1 is already true, it is not evaluated.
- **Condition 3**: Sender is not an executive (e is false), so this condition is false.

Since Condition 1 is true, the priority is determined by this condition.

## Cautions
- Ensure conditions are evaluated in strict order. Default to P3 only if none of the three conditions are met.
- The sender's role (Project Specialist) is not an executive, so e is false.
- The email explicitly asks to follow the usual schedule, making f false.
- No deadline (d) is mentioned, so d is false.