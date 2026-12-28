# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six conditions: service failure, customer impact, workaround availability, deadline, executive sender, and urgent request.

## Possible Strategies
Evaluate the email against six conditions in order. The first true condition determines the priority. If none apply, use the default (P3).

## Retrieved Lessons
- **MX-mx12-h06**: Service failure (a) and urgent request (f) both trigger P0.
- **MX-mx12-h07**: Service failure (a) and customer impact (b) are critical first factors.
- **MX-mx12-h20**: Urgent request (f) overrides other conditions, leading to P0.

## Execution Checklist
1. **Check for service failure (a)**: If true, assign **P0**.
2. **Check for customer impact (b)**: If true, assign **P1**.
3. **Check for no workaround (c)**: If true, assign **P1**.
4. **Check for deadline (d)**: If true, assign **P0**.
5. **Check for executive sender (e)**: If true, assign **P0**.
6. **Check for urgent request (f)**: If true, assign **P0**.
7. **Default**: Assign **P3** if none of the above apply.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Executive status (e) and urgent request (f) only override if they are the first true condition.
- The email's content must be parsed for exact wording (e.g., "urgent" or "immediate action").
- Always prioritize the first true condition in the sequence.