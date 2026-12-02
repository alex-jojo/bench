# Determine Email Priority Based on Conditions and Default

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process to determine urgency based on service failure, customer impact, workaround availability, and executive/urgent request factors.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If not, check if the customer's business is affected (b). If true, assign **P1**.
3. If not, check if no workaround is available (c). If true, assign **P2**.
4. If none of the above conditions are met:
   - If the sender is an executive (e) or explicitly asks for urgent action (f), reuse the logic from **MX-mx08-h02**.
   - Otherwise, default to **P3**.

## Retrieved Lessons
- **a**: The email reports a service failure (e.g., "internal processing service has failed").
- **b**: The customer's business is affected (e.g., "customer has confirmed their work is blocked").
- **c**: No workaround is available (e.g., "no workaround is available for this request").
- **d**: A deadline is stated (e.g., "delivery must be completed by 09:00 on November 10").
- **e**: The sender is an executive (e.g., "Project Specialist" role).
- **f**: The sender explicitly asks for urgent action (e.g., "Please follow up on the usual schedule" → **false**).

## Execution Checklist
- **Check condition a**: "Internal processing service has failed" → **true** → Assign **P0**.
- **Check condition b**: "Customer's work is blocked" → **true**, but **a** is already true → **P0** remains.
- **Check condition c**: "Workaround is available" → **false** → **P0** remains.
- **Check condition d**: "Deadline of 09:00 on November 10" → **true**, but **a** is already true → **P0** remains.
- **Check condition e**: Sender is "Project Specialist" → **false**.
- **Check condition f**: "Please follow up on the usual schedule" → **false**.

## Cautions
- Conditions (a, b, c) must be evaluated in order. If **a** is true, **b** and **c** are skipped.
- The deadline (d) and sender role (e) only apply if **a**, **b**, or **c** are false.
- The email's request to follow the usual schedule (f) explicitly negates urgency, even with a deadline.