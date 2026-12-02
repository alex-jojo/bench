# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on organizational policy, considering service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Check if the customer's business is affected (b). If true, assign P0.
3. Check if no workaround is available (c). If true, assign P2.
4. Check if a deadline is stated (d). If true, assign P1.
5. Check if the sender is an executive (e). If true, assign P0.
6. Check if the sender explicitly asks for urgent or immediate action (f). If true, assign P0.

## Retrieved Lessons
- **MX-mx09-h10**: No workaround (c) triggers P2.
- **MX-mx09-h14**: Service failure (a) triggers P0.
- **MX-mx09-h17**: Deadline (d) and urgent request (f) together trigger P2.
- **MX-mx09-h11**: Non-urgent request (f) overrides deadline (d), leading to P3.
- **MX-mx09-h16**: Customer impact (b) alone triggers P3 if no other conditions are met.

## Execution Checklist
- **Check for service failure (a)**: If true, assign P0.
- **Check for customer impact (b)**: If true, assign P0.
- **Check for no workaround (c)**: If true, assign P2.
- **Check for deadline (d)**: If true, assign P1.
- **Check if sender is executive (e)**: If true, assign P0.
- **Check for urgent request (f)**: If true, assign P0.
- **If none of the above**, assign P3.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Deadlines and executive senders may override other factors if they meet the priority criteria.
- The presence of a deadline (d) or urgent request (f) does not override a service failure (a) or customer impact (b).
- If the sender requests a non-urgent schedule (f), the priority defaults to P3 even if other conditions are met.
- Always prioritize the first true condition in the ordered sequence.