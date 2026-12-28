# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failures, customer impact, workarounds, deadlines, sender role, and urgency.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer's business is affected (b). If true, assign P1.
3. If no customer impact, check if no workaround is available (c). If true, assign P2.
4. If none of the above, evaluate deadlines (d), executive sender (e), or urgent request (f) to assign P3.

## Retrieved Lessons
- **MX-mx06-h14**: Service failure (a) takes precedence over other factors.
- **MX-mx06-h10**: Urgent request (f) and deadline (d) override service failure (a) when both are true.
- **MX-mx06-h12**: Service failure (a) is the first true condition and determines P0.
- **MX-mx06-h20**: Executive sender (e) and urgent request (f) influence priority when a, b, c are false.
- **MX-mx06-h04**: Deadline (d) and urgent request (f) override customer impact (b) when both are true.

## Execution Checklist
1. **Check service failure (a)**: Is the internal processing service running normally? (False in this case)
2. **Check customer impact (b)**: Is the customer's work unaffected? (False in this case)
3. **Check workaround availability (c)**: Is a workaround available? (True in this case)
4. **Check deadline (d)**: Is there a stated deadline? (False in this case)
5. **Check executive sender (e)**: Is the sender an executive? (True in this case)
6. **Check urgent request (f)**: Is there an explicit request for urgent action? (True in this case)

## Cautions
- Always evaluate conditions in order (a, b, c) first. If none are true, use the default (P3).
- Executive sender (e) and urgent request (f) are only considered if a, b, c are false.
- The presence of a workaround (c) reduces urgency but does not negate the priority if a, b, c are false.
- Ensure the email's content is fully parsed to identify all relevant facts (a, b, c, d, e, f).