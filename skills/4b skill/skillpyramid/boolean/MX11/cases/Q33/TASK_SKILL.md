# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, business impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against six conditions (a-f) in order. The first true condition determines the priority. If none are true, use the default (P3). Conditions are evaluated as: a (service failure), b (business impact), c (no workaround), d (deadline), e (executive), f (urgent request).

## Retrieved Lessons
- **MX-mx11-h04**: Urgent request (f) triggers P0.
- **MX-mx11-h09**: Executive role (e) and deadline (d) justify P2.
- **MX-mx11-h10**: Explicit urgent request (f) triggers P0.

## Execution Checklist
1. **Check for service failure (a)**: The email states the internal processing service has failed. **True**.
2. **Check for business impact (b)**: The customer's work is blocked. **True**.
3. **Check for no workaround (c)**: No workaround is available. **True**.
4. **Check for deadline (d)**: No deadline mentioned. **False**.
5. **Check for executive sender (e)**: Sender is a Chief Operating Officer. **True**.
6. **Check for urgent request (f)**: "This is urgent. Please act immediately..." **True**.

**Priority Determination**: 
- The first true condition in order is **a (service failure)**, which maps to **P0**. 
- However, **f (urgent request)** is also true, but the priority is determined by the first true condition in the ordered checks. 
- The email's urgent request (f) and service failure (a) both indicate high urgency, but the first true condition (a) takes precedence.

## Cautions
- Ensure conditions are evaluated in order (a-f). 
- Use the default (P3) only if none of the conditions are true. 
- The presence of multiple true conditions (e.g., a, f) does not override the priority determined by the first true condition.