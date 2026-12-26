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
- **a**: The email reports a service failure (true in this case).
- **e**: The sender is an executive (true in this case).
- **f**: The sender does not explicitly ask for urgent action (false, as they ask to follow the usual schedule).

## Execution Checklist
- **Check for service failure (a)**: The email states "internal processing service has failed" → **True** → Assign **P0**.
- **Check customer impact (b)**: "Customer has confirmed their work is proceeding normally" → **False**.
- **Check workaround availability (c)**: "We have verified that a workaround is available" → **False**.
- **Check deadline (d)**: "We have not agreed on a delivery date" → **False**.
- **Check sender role (e)**: "Sender role: Chief Operating Officer" → **True**.
- **Check urgent request (f)**: "Please follow up on the usual schedule" → **False** (no explicit urgent request).

## Cautions
- Conditions (a, b, c) must be evaluated in strict order. Since **a** is true, **P0** is assigned immediately.
- The sender being an executive (e) does not override condition **a** in this case.
- The email explicitly asks to follow the usual schedule, making **f** false.