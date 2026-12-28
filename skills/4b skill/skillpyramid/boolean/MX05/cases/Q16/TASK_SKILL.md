# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email based on service failure, customer impact, workarounds, deadlines, executive sender, and urgent requests.

## Possible Strategies
Evaluate the email against the following conditions in order:
1. **Service Failure (a)**: If the email reports a service failure, assign P0.
2. **Customer Impact (b)**: If the customer's business is affected, assign P1.
3. **No Workaround (c)**: If no workaround is available, assign P2.
4. **Deadline (d)**: If a deadline is stated, assign P0.
5. **Executive Sender (e)**: If the sender is an executive, assign P0.
6. **Urgent Request (f)**: If the sender explicitly requests urgent action, assign P1.

If none of the above conditions are met, default to P3.

## Retrieved Lessons
- **MX-mx05-h06**: No workaround (c) leads to P2.
- **MX-mx05-h12**: Service failure (a) and customer impact (b) lead to P0.
- **MX-mx05-h09**: Urgent request (f) and no deadline (d) lead to P1.

## Execution Checklist
- **Check for service failure (a)**: Is the email reporting a service failure?
- **Check for customer impact (b)**: Is the customer's business affected?
- **Check for no workaround (c)**: Is a workaround unavailable?
- **Check for deadline (d)**: Is a deadline stated?
- **Check for executive sender (e)**: Is the sender an executive?
- **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?

## Cautions
- Conditions are evaluated in order. The first true condition determines the priority.
- Default priority (P3) applies only when none of the conditions are met.
- Ensure the email content is fully analyzed for all relevant facts.
- The presence of multiple true conditions does not override the first true condition.