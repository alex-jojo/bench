# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on six conditions: service failure, business impact, workaround availability, deadline, sender role, and explicit urgency.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If none of a, b, c are true, evaluate the remaining conditions (d, e, f) in order. If any are true, assign the corresponding priority. Otherwise, default to P3.

## Retrieved Lessons
- **MX-mx07-h05**: Prioritize P1 if the customer's business is affected (b).
- **MX-mx07-h04**: Assign P2 if no workaround is available (c) and a, b are false.
- **MX-mx07-h08**: Prioritize deadlines (d) or executive senders (e) over other conditions.
- **MX-mx07-h20**: Service failure (a) takes precedence over other factors.

## Execution Checklist
- **Check a (service failure)**: Is the email reporting a service failure? If yes, assign P0.
- **Check b (customer's business affected)**: Is the customer's work blocked or affected? If yes, assign P1.
- **Check c (no workaround available)**: Is there no workaround for the issue? If yes, assign P2.
- **Check d (deadline)**: Is there a stated deadline? If yes, assign P0.
- **Check e (executive sender)**: Is the sender an executive? If yes, assign P0.
- **Check f (urgent request)**: Does the sender explicitly ask for urgent action? If yes, assign P0.
- **Default**: If none of the above, assign P3.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).
- Service failure (a) and executive status (e) override other conditions if true.
- Deadlines (d) and explicit urgency (f) may override lower-priority conditions.
- Ensure the email's content is analyzed accurately to avoid misclassifying facts.