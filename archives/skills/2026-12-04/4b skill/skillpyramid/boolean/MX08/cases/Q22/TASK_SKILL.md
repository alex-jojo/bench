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
- **a**: Service failure is explicitly stated in the email body. The email says "the internal processing service is running normally," so **a is false**.
- **b**: The customer's business is affected. The email states "the customer has confirmed that their work is blocked and cannot proceed for now," so **b is true**.
- **c**: No workaround is available. The email mentions "there is currently no workaround available for this request," so **c is true**.
- **d**: A deadline is stated ("delivery must be completed by 09:00 on November 10"), but this is only relevant if a, b, or c are false.
- **e**: The sender is an executive (Chief Operating Officer), so **e is true**.
- **f**: The sender explicitly asks to follow the usual schedule, which negates urgent action, so **f is false**.

## Execution Checklist
- **Check a**: Service failure? No (service is running normally).
- **Check b**: Customer's business affected? Yes (work blocked).
- **Check c**: No workaround? Yes (no workaround available).
- **Check e/f**: Sender is executive (e is true), but f is false (no urgent request).

## Cautions
- Conditions (a, b, c) must be evaluated in strict order. If b is true, c is not checked.
- The deadline (d) is only relevant if a, b, or c are false.
- The sender's executive role (e) overrides the default priority only if f is true.
- Default priority (P3) applies when none of the conditions are met and no urgent request is made.