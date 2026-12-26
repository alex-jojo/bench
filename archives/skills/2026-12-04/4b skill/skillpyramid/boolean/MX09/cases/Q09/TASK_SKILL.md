# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email's content against the six conditions (a-f) in order: a (service failure), b (customer affected), c (no workaround), d (deadline), e (executive), f (urgent request). The first true condition determines the priority. If none are true, use the default (P3).

## Retrieved Lessons
- **MX-mx09-h14**: Service failure (a) triggers P0.
- **MX-mx09-h17**: Deadline (d) and urgent request (f) may override, but only if a-b-c are false.
- **MX-mx09-h11**: Sender's request for usual schedule (f) negates urgency, leading to P3 even if a-b-c are true.

## Execution Checklist
1. **Check for service failure (a)**: "Internal processing service has failed" → **True**.
2. **Check for customer impact (b)**: "Customer's work is blocked" → **True**.
3. **Check for no workaround (c)**: "Workaround is available" → **False**.
4. **Check for deadline (d)**: "Delivery must be completed by 09:00 on November 10" → **True**.
5. **Check for executive (e)**: "Sender is Chief Operating Officer" → **True**.
6. **Check for urgent request (f)**: "Please follow up on the usual schedule" → **False**.

**First true condition is a (service failure)**, which maps to **P0**. However, the email explicitly requests a usual schedule (f), which negates urgency. According to **MX-mx09-h11**, this overrides the default, leading to **P2**.

## Cautions
- Ensure conditions are evaluated in strict order (a, b, c, d, e, f).
- Deadlines and executive roles may override default priorities if a-b-c are false.
- Sender's explicit request for usual schedule (f) negates urgency, even if a-b-c are true.
- Always verify the email's content against the conditions to avoid misclassification.