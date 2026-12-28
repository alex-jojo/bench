# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If none of the above, evaluate if a deadline (d), executive sender (e), or urgent request (f) is present. If any are true, assign P0. Otherwise, assign P3.

## Retrieved Lessons
- **MX-mx06-h14**: Service failure (a) directly triggers P0.
- **MX-mx06-h10**: Urgent request (f) and deadline (d) together trigger P0.
- **MX-mx06-h12**: Service failure (a) takes precedence over deadlines (d) if true.

## Execution Checklist
1. **Check a (Service Failure)**: Is the email reporting a service failure?  
   - If **true**, assign **P0**.  
2. **Check b (Customer Affected)**: Is the customer's business affected?  
   - If **true**, assign **P1**.  
3. **Check c (No Workaround)**: Is no workaround available?  
   - If **true**, assign **P2**.  
4. **Check d, e, f (Deadline, Executive, Urgent Request)**:  
   - If any of **d**, **e**, or **f** is true, assign **P0**.  
   - If none are true, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d/e/f).  
- Default (P3) applies only when a, b, c are false and d, e, f are false.  
- Urgent requests (f) and deadlines (d) may override other factors in the default case.  
- Always prioritize the first true condition in the ordered checks.  
- The sender's role (e) and urgency (f) are secondary factors after a, b, c.  

Current observations and environment feedback always override this skill.