# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email based on six conditions: service failure, customer impact, workaround availability, deadline, sender role, and urgency.

## Possible Strategies
Evaluate the email against the six conditions in order of precedence: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), and f (urgent request). The first true condition determines the priority. If none are true, use the default (P3).

## Retrieved Lessons
- **MX-mx12-h16**: If the customer's business is affected (b) but a workaround is available (c), prioritize P2.
- **MX-mx12-h18**: Service failure (a) directly maps to P0, overriding other factors.
- **MX-mx12-h02**: A stated deadline (d) overrides other conditions, leading to P0.
- **MX-mx12-h05**: Default priority is P3 if none of the conditions are true.
- **MX-mx12-h06**: Urgent request (f) and service failure (a) map to P0.

## Execution Checklist
1. **Check for service failure (a)**: Is the internal processing service running normally?  
   - **False** (service is running normally).
2. **Check for customer impact (b)**: Is the customer's business affected?  
   - **True** (customer's work is blocked).
3. **Check for no workaround (c)**: Is a workaround available?  
   - **False** (workaround is available).
4. **Check for deadline (d)**: Is a deadline mentioned?  
   - **False** (no deadline agreed).
5. **Check for executive sender (e)**: Is the sender an executive?  
   - **False** (sender is a Project Specialist).
6. **Check for urgent request (f)**: Is there an explicit request for urgent action?  
   - **False** (sender asks to follow the usual schedule).

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d).
- Conflicting facts (e.g., deadline and executive status) must be resolved by the first true condition.
- The presence of a workaround (c) or deadline (d) may override other conditions.
- The sender's role (e) or explicit request (f) should not override the first true condition.