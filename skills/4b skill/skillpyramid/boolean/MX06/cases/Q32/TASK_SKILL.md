# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
1. Evaluate the email for service failure (a), customer impact (b), and workaround availability (c) in order.  
2. If none of these are true, check for deadlines (d), executive sender (e), or urgent request (f) to determine the priority.  
3. Use the first true condition to assign the priority. If all conditions are false, default to P3.

## Retrieved Lessons
- **Service failure (a)**: Directly maps to P0 if true.  
- **Customer impact (b)**: Maps to P1 if true.  
- **No workaround (c)**: Maps to P2 if true.  
- **Deadline (d)**: Maps to P3 if true.  
- **Executive sender (e)**: Elevates priority if true.  
- **Urgent request (f)**: Overrides other conditions if true.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - **False** (service is running normally).  
2. **Check for customer impact (b)**: Is the customer's business affected?  
   - **True** (customer's work is blocked).  
3. **Check for no workaround (c)**: Is a workaround unavailable?  
   - **False** (workaround is available).  
4. **Check for deadline (d)**: Is a deadline explicitly stated?  
   - **True** (delivery must be completed by 09:00 on November 10).  
5. **Check for executive sender (e)**: Is the sender an executive?  
   - **True** (Chief Operating Officer).  
6. **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - **True** ("This is urgent. Please act immediately...").  

## Cautions
- Conditions are evaluated in strict order (a → b → c → d).  
- Deadlines (d) and urgent requests (f) may override other conditions if true.  
- Always prioritize the first true condition in the ordered checks.  
- Environment feedback may override assumptions about the email's content.  

Current observations and environment feedback always override this skill.