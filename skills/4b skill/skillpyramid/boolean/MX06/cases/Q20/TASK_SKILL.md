# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the urgency of an email into P0-P3 based on service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check for customer impact (b) or no workaround (c). Assign P1 if either is true.
3. If neither a, b, nor c are true, evaluate deadlines (d), executive sender (e), or explicit urgency (f). Assign P2 if any are true.
4. Default to P3 if none of the above conditions are met.

## Retrieved Lessons
- **MX-mx06-h14**: Service failure (a) directly maps to P0, overriding other factors like customer impact (b) or workaround availability (c).
- **MX-mx06-h10**: Explicit urgency (f) and deadline (d) reinforce P0 when service failure (a) is true.
- **MX-mx06-h12**: Service failure (a) takes precedence over deadlines (d) and other factors.

## Execution Checklist
- **Check a (Service failure)**: The email reports a service failure (internal processing service failed). **True**.
- **Check b (Customer affected)**: The customer's work is blocked. **True**, but a is already true.
- **Check c (No workaround)**: A workaround is available. **False**.
- **Check d (Deadline)**: Delivery must be completed by 09:00 on November 10. **True**.
- **Check e (Executive sender)**: Sender is a Project Specialist, not an executive. **False**.
- **Check f (Urgent request)**: "This is urgent. Please act immediately." **True**.

**First true condition is a (service failure)**. Assign **P0**.

## Cautions
- Always evaluate conditions in strict order: a > b > c.
- Deadlines (d) and executive status (e) only matter if a, b, or c are false.
- Explicit urgency (f) reinforces P0 when a is true.
- The presence of multiple true conditions (d, f) does not override the first true condition (a).