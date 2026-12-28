# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P0.
3. If neither a nor b is true, check if no workaround is available (c). If true, assign P1.
4. If none of a, b, c are true, check for a deadline (d). If true, assign P0.
5. If none of the above, check if the sender is an executive (e). If true, assign P0.
6. If none of the above, check if the sender explicitly asks for urgent action (f). If true, assign P0.
7. If all conditions are false, assign P3.

## Retrieved Lessons
- **MX-mx12-h18**: Service failure (a) overrides customer impact (b) and determines P0.
- **MX-mx12-h02**: Deadlines (d) override other conditions and determine P0.
- **MX-mx12-h16**: Executive role (e) elevates urgency (f) to P0.
- **MX-mx12-h05**: Deadline (d) and executive (e) may override default (P3) if true.

## Execution Checklist
- **Check a (Service failure)**: Is the email reporting a service failure?  
  - Yes → Assign **P0**.  
  - No → Proceed to check b.
- **Check b (Customer affected)**: Is the customer's business affected?  
  - Yes → Assign **P0**.  
  - No → Proceed to check c.
- **Check c (No workaround)**: Is there no workaround available?  
  - Yes → Assign **P1**.  
  - No → Proceed to check d.
- **Check d (Deadline)**: Is there a stated deadline?  
  - Yes → Assign **P0**.  
  - No → Proceed to check e.
- **Check e (Executive)**: Is the sender an executive?  
  - Yes → Assign **P0**.  
  - No → Proceed to check f.
- **Check f (Urgent action)**: Does the sender explicitly ask for urgent action?  
  - Yes → Assign **P0**.  
  - No → Assign **P3**.

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).  
- Deadlines (d) and executive status (e) override other conditions if true.  
- If a service failure (a) is confirmed, prioritize P0 regardless of other factors.  
- If the sender is an executive (e) and asks for urgent action (f), prioritize P0.  
- If no conditions are true, default to P3.  
- Environment feedback always overrides this skill.