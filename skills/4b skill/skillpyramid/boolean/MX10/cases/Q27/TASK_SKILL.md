# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx10-h14**: If a service failure (a) is confirmed, prioritize P0 regardless of other factors.
- **MX-mx10-h03**: If the customer's business is affected (b) and no workaround is available (c), prioritize P2.
- **MX-mx10-h13**: If a service failure (a) and customer impact (b) are true but no deadline (d) or urgency (f) is mentioned, prioritize P1.

## Execution Checklist
- **Check for service failure (a)**: The email states the internal processing service has failed. ✅ True.
- **Check for customer impact (b)**: The customer's work is blocked and cannot proceed. ✅ True.
- **Check for no workaround (c)**: No workaround is available. ✅ True.
- **Check for deadline (d)**: Delivery must be completed by 09:00 on November 10. ✅ True.
- **Check for sender role (e)**: Sender is a Chief Operating Officer (executive). ✅ True.
- **Check for urgent request (f)**: Sender asks to follow the usual schedule. ❌ False.

## Cautions
- Conditions are evaluated in strict order (a → b → c). Even if multiple conditions are true, the first true condition determines the priority.
- Deadline (d) and sender role (e) are not part of the three conditions (a, b, c) but may influence the priority indirectly.
- If a service failure (a) is true, it overrides all other conditions and assigns P0.