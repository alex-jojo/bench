# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on the organization's policy, considering service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If not, check if a deadline is stated (d). If true, assign P1.
5. If not, check if the sender is an executive (e). If true, assign P1.
6. If not, check if the sender explicitly asks for urgent action (f). If true, assign P0.
7. If none of the above, default to P3.

## Retrieved Lessons
- **MX-mx09-h10**: If no workaround (c) is true, assign P2. This applies when a and b are false.
- **MX-mx09-h14**: Service failure (a) takes precedence over other conditions, assigning P0.
- **MX-mx09-h17**: Deadlines (d) and executive requests (e/f) are secondary if a, b, c are false.

## Execution Checklist
- **Check a (service failure)**: Does the email report a service failure? If yes, assign P0.
- **Check b (customer affected)**: Is the customer's business impacted? If yes, assign P1.
- **Check c (no workaround)**: Is there no workaround available? If yes, assign P2.
- **Check d (deadline)**: Is there a stated deadline? If yes, assign P1.
- **Check e (executive)**: Is the sender an executive? If yes, assign P1.
- **Check f (urgent request)**: Does the sender explicitly ask for urgent action? If yes, assign P0.
- **Default**: If none of the above, assign P3.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Each fact (a-f) is used exactly once.
- Executive status (e) only applies if a-b-c are false.
- Deadlines (d) and urgent requests (f) do not override service failures (a) or customer impact (b).
- Always prioritize the first true condition in the order specified.