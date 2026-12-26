# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority based on service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f) conditions. Assign P0-P3 according to the first true condition or default logic.

## Possible Strategies
1. **Check service failure (a)**: Confirm if the email reports a service failure.
2. **Check customer impact (b)**: Verify if the customer's business is affected.
3. **Check no workaround (c)**: Determine if no workaround is available.
4. **Evaluate deadline (d), executive (e), or urgent request (f)**: If a/b/c are false, prioritize based on d/e/f.

## Retrieved Lessons
- **Service failure (a)**: If true, prioritize as P0 (overrides all other conditions).
- **Customer impact (b)**: If true, prioritize as P0 (overrides all other conditions).
- **No workaround (c)**: If true, prioritize as P2.
- **Deadline (d) or executive (e)**: If true, prioritize as P1 (executive overrides deadline).
- **Urgent request (f)**: If true, prioritize as P0 (overrides all other conditions).

## Execution Checklist
- **Check service failure (a)**: The email states "internal processing service is running normally" → **a = false**.
- **Check customer impact (b)**: The customer's work is "proceeding normally" → **b = false**.
- **Check no workaround (c)**: A workaround is "available" → **c = false**.
- **Evaluate deadline (d), executive (e), or urgent request (f)**:
  - **Deadline (d)**: "Delivery must be completed by 09:00 on November 10" → **d = true**.
  - **Executive (e)**: Sender is "Chief Operating Officer" → **e = true**.
  - **Urgent request (f)**: "Please follow up on the usual schedule" → **f = false**.
- **Priority Decision**: Since a/b/c are false, evaluate d/e/f. Executive (e) takes precedence over deadline (d) → **P1**.

## Cautions
- Ensure conditions are evaluated in order: a → b → c → d/e/f.
- Default to P3 only if all conditions (a, b, c, d, e, f) are false.
- Avoid assuming urgency from deadlines alone; explicit urgent requests (f) trigger P0.