# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on email content using a structured decision framework.

## Possible Strategies
1. **Check for urgent request (f)**: If the sender explicitly requests urgent action, prioritize as P0.
2. **Evaluate customer impact (b) or no workaround (c)**: If either is true, prioritize as P1.
3. **Check for deadline (d)**: If a deadline is stated, prioritize as P1.
4. **Default to P3**: If none of the above conditions apply.

## Retrieved Lessons
- **Urgent request (f)**: Directly triggers P0 priority.
- **Customer impact (b) or no workaround (c)**: Triggers P1 when urgent request is false.
- **Deadline (d)**: Triggers P1 when higher-priority conditions are not met.
- **Executive sender (e)**: Triggers P2 if urgent request is false, but this email's sender is not an executive.

## Execution Checklist
1. **Check for urgent request (f)**: The email states "This is urgent. Please act immediately," so f is true → **Assign P0**.
2. **If f is false**: Check if customer's business is affected (b) or no workaround exists (c). Both are true → Assign P1.
3. **If f and b/c are false**: Check for stated deadline (d). Deadline is present → Assign P1.
4. **Default**: If none of the above, assign P3.

## Cautions
- **Urgent request (f)** takes precedence over all other conditions.
- **Deadline (d)** and **customer impact (b)** are secondary unless urgent request is false.
- **No workaround (c)** is a strong indicator of urgency but is overridden by explicit urgent requests.

Current observations and environment feedback always override this skill.