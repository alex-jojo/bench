# Determine Email Priority Based on Conditions and Default

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process to determine urgency based on service failure, customer impact, workaround availability, and executive/urgent request factors.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If not, check if the customer's business is affected (b). If true, assign **P1**.
3. If not, check if no workaround is available (c). If true, assign **P2**.
4. If none of the above conditions are met:
   - Check if the sender is an executive (e) or explicitly asks for urgent action (f). If true, apply logic from **MX-mx08-h02**.
   - Otherwise, default to **P3**.

## Retrieved Lessons
- **a**: Service failure is explicitly stated as "internal processing service is running normally" → **false**.
- **b**: Customer confirms "work is proceeding normally" → **false**.
- **c**: "There is currently no workaround available" → **true** → assign **P2**.
- **d**: No deadline agreed → **false**.
- **e**: Sender is "Project Specialist" → **false**.
- **f**: "Please follow up on the usual schedule" → **false** (no urgent request).

## Execution Checklist
- **Check condition a**: Service failure? → **No**.
- **Check condition b**: Customer impact? → **No**.
- **Check condition c**: No workaround? → **Yes** → Assign **P2**.
- **Check condition d**: Deadline? → **No**.
- **Check condition e**: Executive sender? → **No**.
- **Check condition f**: Urgent request? → **No**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Default priority (P3) applies only when none of the conditions are met and no urgent request is made.
- The email explicitly states no workaround is available, which directly triggers P2.