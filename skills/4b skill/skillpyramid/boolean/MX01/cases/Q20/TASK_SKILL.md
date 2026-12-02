# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## Possible Strategies
Evaluate the email content for the six conditions (a-f) in the specified order. The first true condition determines the priority. If none are true, default to P3.

## Retrieved Lessons
- **MX-mx01-priority-determination**: Uses condition hierarchy for priority assignment, prioritizing service failure (a) over other conditions.

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure (confirmed by technical team). → **True** → Assign **P0**.
2. **Check for customer impact (b)**: The customer's work is blocked. → **True** but overridden by a → **P0**.
3. **Check for no workaround (c)**: A workaround is available. → **False**.
4. **Check for deadline (d)**: Delivery must be completed by 09:00 on November 10. → **True** but overridden by a → **P0**.
5. **Check for executive sender (e)**: Sender is a Project Specialist. → **False**.
6. **Check for urgent request (f)**: Sender explicitly asks for immediate action. → **True** but overridden by a → **P0**.
7. **Default (P3)**: Not applicable as a condition is true.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Deadlines (d) and urgent requests (f) override lower-priority conditions if true.
- Default (P3) applies only when none of the conditions are true.
- Current observations and environment feedback always override this skill.