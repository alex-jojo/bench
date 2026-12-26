# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check for a deadline (d). If true, assign P0.
3. If no service failure or deadline, check if the sender is an executive (e). If true, assign P1.
4. If none of the above, check for urgency (f) or no workaround (c). If either is true, assign P1 or P2 based on context.
5. If all conditions are false, assign P3.

## Retrieved Lessons
- **MX-mx03-h09**: Service failure (a) and executive role (e) with no workaround (c) lead to P2 if customer is unaffected (b).
- **MX-mx03-h15**: Service failure (a) and no workaround (c) with no urgency (f) default to P3.
- **MX-mx03-h04**: No workaround (c) and unaffected customer (b) lead to P1.
- **MX-mx03-h01**: Executive role (e) without urgency (f) or deadline (d) leads to P1.

## Execution Checklist
1. **Check service failure (a)**: The email reports a service failure (true).
2. **Check deadline (d)**: The email states a deadline (true).
3. **Check sender role (e)**: The sender is an executive (true).
4. **Check urgency (f)**: The sender requests a normal schedule (false).
5. **Check workaround (c)**: No workaround is available (true).
6. **Check customer impact (b)**: Customer is unaffected (false).

**Priority Determination**:
- **Condition 1 (a)** is true → **P0** (service failure).
- **Condition 2 (d)** is true but is not the first true condition → P0 remains.
- **Condition 3 (e)** is true but is not the first true condition → P0 remains.
- **Condition 4 (f)** is false.
- **Condition 5 (c)** is true but is not the first true condition → P0 remains.

## Cautions
- Ensure conditions are evaluated in strict order: a → d → e → f/c.
- Deadlines and executive roles may override service failures if they are the first true condition.
- No workaround (c) or urgency (f) only affect priority if they are the first true condition after a, d, e.
- Always verify environment feedback overrides the final decision.