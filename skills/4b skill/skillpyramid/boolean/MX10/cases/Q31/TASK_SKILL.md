# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on conditions related to service failures, customer impact, workarounds, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email against the three priority conditions (a, b, c) in order. If none apply, default to P3. Conditions prioritize service failure (a), customer impact (b), and workaround availability (c). Deadlines (d) and sender role (e) influence priority only if higher conditions are not met.

## Retrieved Lessons
- **MX-mx10-h03**: If the customer's business is affected (b) and no workaround is available (c), prioritize P2. However, if only b is true, P2 applies.
- **MX-mx10-h14**: If no workaround is available (c), prioritize P0 regardless of other factors.
- **MX-mx10-h13**: If service failure (a) and customer impact (b) are true, but no deadline (d) or urgent request (f), prioritize P1.
- **MX-mx10-h10**: If service failure (a) and deadline (d) are true, prioritize P0. Executive involvement (e) or urgent request (f) do not override this unless a is false.
- **MX-mx10-h04**: If service failure (a) is true but customer is unaffected (b false) and workaround exists (c false), prioritize P0. However, deadlines (d) and executive status (e) may influence priority if a is false.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - **False** (service is running normally).

2. **Check for customer business impact (b)**: Is the customer's work blocked?  
   - **True** (customer confirmed work is blocked).

3. **Check for no workaround (c)**: Is a workaround unavailable?  
   - **False** (workaround is available).

4. **Check for deadline (d)**: Is there a stated deadline?  
   - **True** (delivery must be completed by 09:00 on November 10).

5. **Check for executive sender (e)**: Is the sender an executive?  
   - **False** (sender is a Project Specialist).

6. **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - **False** (sender requests to follow the usual schedule).

**Priority Determination**:  
- The first true condition is **b** (customer's business is affected).  
- Since **b** is true, the priority is **P2**.  
- Deadlines (d) and other factors (e, f) do not override the first true condition (b).

## Cautions
- Conditions are evaluated in strict order (a > b > c).  
- Deadlines (d) and sender role (e) only influence priority if higher conditions (a, b, c) are not met.  
- Ensure all six facts are applied exactly once.  
- The default (P3) is only used if none of a, b, c are true.  
- Always prioritize based on the first true condition among a, b, c.  
- The email's deadline (d) is noted but does not override the priority determined by the first true condition (b).