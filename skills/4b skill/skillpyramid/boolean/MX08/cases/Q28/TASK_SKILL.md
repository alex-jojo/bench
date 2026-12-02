# Determine Email Priority Based on Conditions and Default

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process to determine urgency based on service failure, customer impact, workaround availability, and executive/urgent request factors.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If not, check if the customer's business is affected (b). If true, assign **P1**.
3. If not, check if no workaround is available (c). If true, assign **P2**.
4. If none of the above conditions are met:
   - Check if the sender is an executive (e) or explicitly asks for urgent action (f). If true, reuse logic from **MX-mx08-h02**.
   - Otherwise, default to **P3**.

## Retrieved Lessons
- **a**: The email reports a service failure (confirmed in the body: "internal processing service has failed and has not yet recovered").
- **b**: The customer's business is unaffected (explicitly stated: "customer has confirmed that their work is proceeding normally and is unaffected").
- **c**: A workaround is available (explicitly stated: "we have verified that a workaround is available for this request").
- **e**: The sender is a Project Specialist, not an executive.
- **f**: The sender explicitly requests to "follow up on the usual schedule" (indicates no urgent request).

## Execution Checklist
- **Check condition a**: The email reports a service failure → **True**. Assign **P0**.
- **Check condition b**: Customer's business is affected → **False**.
- **Check condition c**: No workaround available → **False**.
- **Check condition e**: Sender is an executive → **False**.
- **Check condition f**: Explicit urgent request → **False** (sender requests usual schedule).

## Cautions
- Conditions (a, b, c) must be evaluated in order. Service failure (a) takes precedence over customer impact (b) and workaround availability (c).
- The sender's role (e) and explicit urgency (f) only influence the default priority when none of the conditions (a, b, c) apply.
- The email explicitly states a service failure (a) and confirms the customer is unaffected (b), but since a is true, P0 is the correct priority.