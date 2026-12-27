# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email against the six conditions (a-f) in order. The first true condition determines the priority. If none are true, use the default (P3).

## Retrieved Lessons
- **a (service failure)**: True (internal processing service has failed).
- **b (customer affected)**: False (customer's work is unaffected).
- **c (no workaround)**: True (no workaround available).
- **d (deadline)**: False (no deadline mentioned).
- **e (executive)**: True (sender is an executive).
- **f (urgent request)**: True (explicit request for immediate action).

## Execution Checklist
1. **Check for service failure (a)**: The email states the internal processing service has failed. **True**.
2. **Check for customer impact (b)**: The customer confirms their work is unaffected. **False**.
3. **Check for no workaround (c)**: The email explicitly states no workaround is available. **True**.
4. **Check for deadline (d)**: No deadline is mentioned. **False**.
5. **Check for executive sender (e)**: Sender is the Chief Operating Officer. **True**.
6. **Check for urgent request (f)**: The email explicitly requests immediate action. **True**.

**First true condition is a (service failure)**, which maps to **P0**.

## Cautions
- Conditions are evaluated in strict order. Always check a before b, c, etc.
- Ensure the email content is accurately analyzed, as retrieved skills may reflect different scenarios.
- The executive role (e) and urgent request (f) are secondary to service failure (a) in this case.