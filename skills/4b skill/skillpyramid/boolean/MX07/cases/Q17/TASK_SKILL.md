# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on organizational policy, evaluating service failure, business impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
1. Evaluate conditions in order: a (service failure), b (customer affected), c (no workaround). 
2. If none apply, assess d (deadline) or e (executive sender). 
3. Use default (P3) if no conditions or overrides apply.

## Retrieved Lessons
- **MX-mx07-h05**: If the customer's business is affected (b), assign P1. 
- **MX-mx07-h08**: If deadline (d) or executive (e) is true, prioritize P1. 
- **MX-mx07-h04**: If no workaround (c) is true, assign P2. 
- **MX-mx07-h20**: Service failure (a) overrides all other conditions, assigning P0. 
- **MX-mx07-h11**: Deadline (d) and executive (e) override service failure (a), assigning P2.

## Execution Checklist
1. **Check a (Service Failure):** Is the internal processing service running normally?  
   - **False** (service is running normally).  
2. **Check b (Customer Affected):** Is the customer's business unaffected?  
   - **False** (customer confirmed unaffected).  
3. **Check c (No Workaround):** Is a workaround available?  
   - **False** (workaround is available).  
4. **Check d (Deadline):** Is a deadline stated?  
   - **True** (delivery must be completed by 09:00 on November 10).  
5. **Check e (Executive Sender):** Is the sender an executive?  
   - **True** (Chief Operating Officer).  
6. **Assign Priority:**  
   - Since a, b, c are false, and d/e are true, assign **P1**.  

## Cautions
- Conditions are evaluated in strict order (a → b → c) before default conditions.  
- Deadline (d) and executive (e) override other conditions if true.  
- The default priority is **P3** unless overridden by d/e.  
- Always verify the email's content against the organizational policy.  
- Current observations and environment feedback always override this skill.