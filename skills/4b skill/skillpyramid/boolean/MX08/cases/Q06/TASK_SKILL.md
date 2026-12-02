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
- **b**: The customer's business is affected (e.g., "customer has confirmed their work is proceeding normally" → this is **not** affected, so **b is false**).
- **c**: No workaround is available (e.g., "there is currently no workaround available for this request").
- **d**: Deadline stated (e.g., "we have not agreed on a delivery date" → **d is false**).
- **e**: Sender is an executive (e.g., "Project Specialist" → **e is false**).
- **f**: Sender explicitly asks for urgent action (e.g., "Please follow up on the usual schedule" → **f is false**).

## Execution Checklist
- **Check condition a**: Does the email report a service failure? ✅ Yes ("internal processing service has failed").
- **Assign priority**: Since condition a is true, **P0** is the priority.
- **No further checks**: Conditions b, c, d, e, f are not evaluated once a is true.

## Cautions
- Conditions must be evaluated in strict order. Once a condition is met, subsequent conditions are skipped.
- Default priority (P3) applies only when all conditions (a, b, c, d, e, f) are false.
- The sender's role (e) and explicit urgency request (f) only affect the default case when conditions a, b, c are false.