# Priority Determination Based on Email Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## Possible Strategies
1. **Check for service failure (a)**: If true, assign P0.
2. **Check if customer's business is affected (b)**: If true, assign P1.
3. **Check if no workaround is available (c)**: If true, assign P2.
4. **Check for deadline (d)**: If true, assign P0.
5. **Check if sender is an executive (e)**: If true, assign P0.
6. **Check for urgent request (f)**: If true, assign P0.
7. **Default**: Assign P3 if none of the above conditions are true.

## Retrieved Lessons
- **MX-mx01-priority-determination**: Uses service failure, customer impact, no workaround, deadline, executive sender, and urgent request to determine priority. Conditions are evaluated in strict order (a → b → c → d → e → f), with the first true condition dictating priority. Deadlines and urgent requests override lower-priority conditions if true.

## Execution Checklist
- **Check if a (service failure) is true**: The email reports a service failure? **False** (service is confirmed running normally).
- **Check if b (customer's business affected) is true**: Customer's work is blocked? **True**.
- **Check if c (no workaround available) is true**: No workaround is available? **True** (email states "currently no workaround available").
- **Check if d (deadline) is true**: Deadline of 09:00 on November 10 is agreed? **True**.
- **Check if e (executive sender) is true**: Sender is an executive? **True** (COO).
- **Check if f (urgent request) is true**: Sender explicitly asks for immediate action? **True** ("This is urgent. Please act immediately...").

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f). The first true condition determines priority.
- Deadlines (d) and urgent requests (f) override lower-priority conditions if true.
- Default (P3) applies only when none of the conditions are true.
- Current observations and environment feedback always override this skill.