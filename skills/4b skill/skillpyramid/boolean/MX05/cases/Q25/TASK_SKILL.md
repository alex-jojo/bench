# Hierarchical Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority of an email by systematically evaluating six conditions in a strict hierarchy. The first true condition dictates the priority level (P0-P3), with P3 as the default if no conditions are met.

## Possible Strategies
1. **Check for service failure (a)**: If the email reports a service failure, assign P0 immediately.
2. **Check if business is affected (b)**: If no service failure is reported but business is blocked, assign P1.
3. **Check for no workaround (c)**: If no workaround is available, assign P2.
4. **Check for deadlines (d)**: If a deadline is explicitly stated, assign P1.
5. **Check if sender is an executive (e)**: If the sender is an executive, assign P1.
6. **Check for urgent requests (f)**: If the sender explicitly asks for urgent action, assign P0. A request to follow the usual schedule makes f false.

## Retrieved Lessons
- **Service failure (a)**: The email explicitly states the internal processing service has failed, triggering P0.
- **No workaround (c)**: The email confirms no workaround is available, but this is overridden by condition a.
- **Deadline (d)**: A deadline is mentioned, but condition a takes precedence.

## Execution Checklist
- **Check condition a**: "Internal processing service has failed" → **True** → Assign **P0**.
- **Check condition b**: "Customer's work is blocked" → **True** but overridden by a.
- **Check condition c**: "No workaround available" → **True** but overridden by a.
- **Check condition d**: "Delivery must be completed by 09:00 on November 10" → **True** but overridden by a.
- **Check condition e**: Sender is a Project Specialist → **False**.
- **Check condition f**: "Please follow up on the usual schedule" → **False** (explicit request to follow usual schedule invalidates f).

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f). 
- The default (P3) applies only if all conditions are false.
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts, but only if higher conditions (a-d) are false.
- The email's deadline and business impact are secondary to the service failure, which is the first true condition.