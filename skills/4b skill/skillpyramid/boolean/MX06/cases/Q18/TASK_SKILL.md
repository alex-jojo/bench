# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email's content against six conditions (a-d, e-f) in order. The first true condition determines the priority. If none apply, use the default.

## Retrieved Lessons
- **MX-mx06-h12**: Service failure (a) takes precedence over other conditions. If a is true, the priority is P0.
- **MX-mx06-h15**: If customer's work is blocked (b) and no workaround is available (c), the priority is P1.
- **MX-mx06-h06**: Executive sender (e) and urgent request (f) can influence priority, but only if earlier conditions are false.
- **MX-mx06-h20**: Service failure (a) with no customer impact and no workaround (c) leads to P1.
- **MX-mx06-h18**: Deadlines (d) and executive involvement (e) can override service failure (a) if present.

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure (a is true).
   - **Action**: Confirm the service failure is reported.
   - **Result**: If true, priority is P0.
2. **Check for customer business impact (b)**: The customer's work is blocked (b is true).
   - **Action**: Verify if the customer's business is affected.
   - **Result**: If true, but a is already true, priority remains P0.
3. **Check for workaround availability (c)**: A workaround is available (c is false).
   - **Action**: Confirm if a workaround is available.
   - **Result**: If false, but a is true, priority remains P0.
4. **Check for deadline (d)**: A deadline is stated (d is true).
   - **Action**: Verify if a deadline is mentioned.
   - **Result**: If true, but a is already true, priority remains P0.
5. **Check for executive sender (e)**: Sender is an executive (e is false).
   - **Action**: Confirm sender role.
   - **Result**: If false, no impact on priority.
6. **Check for urgent request (f)**: Sender explicitly asks for urgent action (f is false).
   - **Action**: Verify if urgent action is requested.
   - **Result**: If false, no impact on priority.

## Cautions
- Conditions are evaluated in strict order. Deadlines and executive status only matter if earlier conditions are false.
- If a service failure (a) is reported, it takes precedence over other factors unless overridden by a deadline (d) or urgent request (f).
- The presence of a workaround (c) does not affect the priority if a service failure (a) is true.