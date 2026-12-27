# Email Priority Determination Based on Service Failure, Customer Impact, Workaround Availability, Deadlines, Executive Status, and Urgent Requests

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a hierarchical condition check, prioritizing service failures, deadlines, and other critical factors before applying defaults.

## Possible Strategies
1. Check if the email reports a service failure (a) or states a deadline (d). If either is true, assign **P0**.
2. If not, check if the customer's business is affected (b) or the sender is an executive (e). If either is true, assign **P1**.
3. If not, check if no workaround is available (c) or urgent action is requested (f). If either is true, assign **P2**.
4. If none of the above conditions are met, assign **P3**.

## Retrieved Lessons
- **MX-mx08-priority-determination**: Uses conditions a, b, c, d, e, f to determine priority. Conditions are evaluated in strict order (1 → 2 → 3), with deadlines (d) and executive status (e) not prioritized over service failures (a).

## Execution Checklist
- **Check if a (service failure) or d (deadline) is true**: The email states a deadline (d) for delivery by 09:00 on November 10 → assign **P0**.
- **If not**: Check if b (customer impact) or e (executive) is true → customer's work is blocked (b) but deadline (d) already triggers P0, so no further checks needed.
- **If not**: Check if c (no workaround) or f (urgent request) is true → workaround is available (c is false) and no urgent request (f is false).
- **Default**: If none of the conditions are met, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order. Deadlines (d) override service failures (a) only if explicitly stated.
- The sender's role (Project Specialist) does not qualify as an executive (e is false).
- The email explicitly requests to "follow the usual schedule," which negates urgent action (f is false).
- Always prioritize the first true condition in the hierarchy. Current observations and environment feedback override this skill.