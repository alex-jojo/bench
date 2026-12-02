# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on the sender's role, content, and urgency.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If none of the above, check for a deadline (d). If true, assign P3.
5. If not, check if the sender is an executive (e). If true, assign P0.
6. If not, check if the sender explicitly asks for urgent action (f). If true, assign P0.
7. If none of the above, assign P3 as the default.

## Retrieved Lessons
- **MX-mx09-h03**: The email's sender is an executive (e), but the correct priority is P2, suggesting that the default (P3) is applied when no higher conditions are met.
- **MX-mx09-h17**: An email with a deadline (d) and urgent request (f) is assigned P2, indicating that deadlines and urgent requests may not always override other conditions.
- **MX-mx09-h11**: No workaround (c) and a non-urgent request (f) result in P3, showing that the absence of a workaround can lower the priority.

## Execution Checklist
- **Check a (service failure)**: Is the email reporting a service failure? If yes, assign P0.
- **Check b (customer affected)**: Is the customer's business affected? If yes, assign P1.
- **Check c (no workaround)**: Is no workaround available? If yes, assign P2.
- **Check d (deadline)**: Is there a stated deadline? If yes, assign P3.
- **Check e (executive)**: Is the sender an executive? If yes, assign P0.
- **Check f (urgent action)**: Does the sender explicitly ask for urgent action? If yes, assign P0.
- **Default**: If none of the above, assign P3.

## Cautions
- The priority is determined by the first condition that is true in the order a, b, c, d, e, f.
- The default (P3) applies only when none of the conditions are met.
- The mapping of conditions to priority levels may vary based on organizational policy and context.
- Always verify the email content and sender role to ensure accurate assessment.