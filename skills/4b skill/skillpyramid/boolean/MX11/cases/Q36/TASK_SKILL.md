# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on conditions related to service failure, customer impact, workarounds, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition determines the priority. If none are true, use the default priority.

## Retrieved Lessons
- **MX-mx11-h13**: No workaround (c) and urgent request (f) are both true, but no workaround (c) takes precedence, leading to P1.
- **MX-mx11-h09**: Deadline (d) and urgent request (f) are true, but executive role (e) and urgency justify P2.
- **MX-mx11-h02**: No workaround (c) is true, leading to P2.
- **MX-mx11-h10**: Urgent request (f) is true, leading to P0.
- **MX-mx11-h04**: Urgent request (f) is true, leading to P0.

## Execution Checklist
1. **Check for service failure (a)**: The internal processing service is running normally → **False**.
2. **Check for customer impact (b)**: Customer's work is blocked → **True**.
3. **Check for no workaround (c)**: No workaround is available → **True**.
4. **Check for deadline (d)**: Delivery must be completed by 09:00 on November 10 → **True**.
5. **Check for executive sender (e)**: Sender is a Project Specialist → **False**.
6. **Check for urgent request (f)**: "This is urgent. Please act immediately..." → **True**.

**Priority Determination**:
- **Condition b (customer impact)** is true and comes first in the ordered conditions → **P1**.
- **Condition c (no workaround)** is also true but is secondary to b in the priority hierarchy.
- **Condition f (urgent request)** is true but does not override b in this case.

## Cautions
- Conditions are evaluated in order (a → b → c → d → e → f). Prioritize the first true condition.
- No workaround (c) and urgent request (f) may influence the priority but do not override the first true condition.
- Executive role (e) and deadlines (d) are secondary factors unless the first true condition is not met.