# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service status, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate the email against six conditions (a-f) in order. If a condition is met, assign the corresponding priority. If none apply, use the default (P3).

## Retrieved Lessons
- **MX-mx10-h14**: If a service failure (a) and no workaround (c) are true, prioritize P0. Deadlines (d) and executive roles (e) are secondary.
- **MX-mx10-h04**: If a service failure (a) is true but customer is unaffected (b) and workaround is available (c), prioritize P0. Deadlines (d) and executive roles (e) may elevate priority if a-f conditions are not met.
- **MX-mx10-h13**: If a service failure (a) and customer impact (b) are true but no deadline (d) or urgency (f), prioritize P1.
- **MX-mx10-h10**: If a service failure (a) and deadline (d) are true, prioritize P0. Executive involvement (e) or urgency (f) do not override this unless a is false.
- **MX-mx10-h20**: If no workaround (c) is true, prioritize P0. Deadlines (d) and urgency (f) may suggest P0 even if not explicitly in the three conditions.

## Execution Checklist
1. **Check for service failure (a)**: Is the internal processing service running normally? (False in this case)
2. **Check for customer impact (b)**: Is the customer's work unaffected? (False in this case)
3. **Check for workaround availability (c)**: Is a workaround available? (True in this case)
4. **Check for deadline (d)**: Is there a stated deadline? (True in this case)
5. **Check for executive sender (e)**: Is the sender an executive? (True in this case)
6. **Check for explicit urgency (f)**: Does the sender explicitly ask for urgent action? (False in this case)

**Priority Assignment**:
- If **a**, **b**, or **c** are true, assign priority based on the first true condition.
- If none of **a**, **b**, or **c** are true, use the default (P3).

## Cautions
- Conditions are evaluated strictly in order (a-f). Deadlines (d) and executive roles (e) only influence priority if a-f conditions are not met.
- The presence of deadlines (d) or executive roles (e) does not override the three conditions (a, b, c) unless they are explicitly part of the evaluation.
- Always prioritize based on the first true condition in the ordered sequence of a-f.