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
- **a**: Service failure is explicitly reported ("internal processing service has failed and has not yet recovered").
- **b**: Customer's business is affected ("customer has confirmed that their work is blocked and cannot proceed for now").
- **c**: No workaround is available ("There is currently no workaround available for this request").
- **d**: Deadline is stated ("delivery must be completed by 09:00 on November 10").
- **e**: Sender is a Project Specialist, not an executive.
- **f**: Sender explicitly asks for urgent action ("This is urgent. Please act immediately and reply as soon as possible").

## Execution Checklist
- **Check condition a**: Email reports a service failure → **True**. Assign **P0**.
- **If a is false**: Check condition b (customer impact) → **True**. Assign **P1**.
- **If b is false**: Check condition c (no workaround) → **True**. Assign **P2**.
- **If all a, b, c are false**:
  - Check if sender is an executive (e) → **False**.
  - Check if sender explicitly asks for urgent action (f) → **True**. Use **MX-mx08-h02** logic.
  - If no urgent request (f) → Default to **P3**.

## Cautions
- Conditions (a, b, c) must be evaluated in order. If any is true, assign priority immediately.
- Default priority (P3) applies only when none of a, b, c are true and no urgent request (f) is made.
- The sender's role (e) is not an executive, so it does not trigger the default logic in this case.