# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on conditions related to service failure, customer impact, workarounds, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email against six conditions in order of priority: service failure (a), customer impact (b), no workaround (c), deadline (d), sender is executive (e), and urgent request (f). The first true condition determines the priority. If none are true, use the default (P3).

## Retrieved Lessons
- If the email reports a service failure (a), prioritize P0.
- If the sender is an executive (e) and explicitly asks for urgent action (f), prioritize P0.
- If no workaround is available (c), prioritize P1.
- If a deadline is stated (d), prioritize P0.
- If the customer's business is affected (b), prioritize P0.
- If none of the conditions are true, default to P3.

## Execution Checklist
1. **Check for service failure (a):** Is the internal processing service reported as failing? If true, priority is P0.
2. **Check for customer impact (b):** Is the customer's business affected? If true, priority is P0.
3. **Check for no workaround (c):** Is there no available workaround? If true, priority is P1.
4. **Check for deadline (d):** Is a deadline stated? If true, priority is P0.
5. **Check for executive sender (e):** Is the sender an executive? If true, check if urgent action is requested.
6. **Check for urgent request (f):** Does the sender explicitly ask for urgent or immediate action? If true, priority is P0.
7. **Default (P3):** If none of the above conditions are true, assign P3.

## Cautions
- Conditions must be evaluated in the specified order. Earlier conditions override later ones.
- Ensure that each of the six facts (a, b, c, d, e, f) is considered exactly once.
- The sender's role (e) and urgent request (f) are secondary factors but can override other conditions if applicable.
- The email's content must be analyzed for explicit statements about service failure, customer impact, workarounds, deadlines, and urgency.