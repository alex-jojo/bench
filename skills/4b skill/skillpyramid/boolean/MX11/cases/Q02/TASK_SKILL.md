# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority of an email based on the specified conditions and facts.

## Possible Strategies
Evaluate the email against the conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition determines the priority. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx11-h13**: No workaround (c) and urgent request (f) can lead to P1 if other conditions are false.
- **MX-mx11-h08**: No workaround (c) maps to P2 if other conditions are false.
- **MX-mx11-h09**: Deadline (d) and executive role (e) can influence priority if other conditions are false.
- **MX-mx11-h02**: No workaround (c) leads to P2 if other conditions are false.
- **MX-mx11-h10**: Urgent request (f) leads to P0 if other conditions are false.
- **MX-mx11-h04**: Urgent request (f) leads to P0 if other conditions are false.

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure. If true, priority is P0.
2. **Check for customer impact (b)**: The customer's business is affected. If true, priority is P1.
3. **Check for no workaround (c)**: No workaround is available. If true, priority is P2.
4. **Check for deadline (d)**: A deadline is stated. If true, priority is P2.
5. **Check for executive sender (e)**: The sender is an executive. If true, priority is P0.
6. **Check for urgent request (f)**: The sender explicitly asks for urgent action. If true, priority is P0.
7. **Default to P3**: If none of the above conditions are true, default to P3.

## Cautions
- Conditions must be evaluated in order (a, b, c, d, e, f).
- Urgent request (f) and deadline (d) only override if a, b, c are false.
- Ensure that each fact is used exactly once across the conditions and default.