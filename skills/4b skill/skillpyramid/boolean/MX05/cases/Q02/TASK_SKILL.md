# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a) or customer impact (b).  
2. Evaluate if no workaround is available (c).  
3. Check for a stated deadline (d).  
4. Assess if the sender explicitly requests urgent action (f).  
5. Default to P3 if none of the above conditions apply.

## Retrieved Lessons
- **No workaround (c)**: Triggers P2 (e.g., MX-mx05-h06).  
- **Deadline (d)**: Triggers P3 (e.g., MX-mx05-h19).  
- **Urgent request (f)**: Triggers P0 (e.g., MX-mx05-h09).  
- **Order matters**: Conditions are evaluated in sequence (c → d → f).  

## Execution Checklist
1. **Check for no workaround (c)**:  
   - "There is currently no workaround available for this request." → **True**.  
   - **Assign P2** (no workaround available).  
2. **If c is false**, check for deadline (d):  
   - "Delivery must be completed by 09:00 on November 10." → **True**.  
   - **Assign P3** (deadline).  
3. **If d is false**, check for urgent request (f):  
   - "This is urgent. Please act immediately." → **True**.  
   - **Assign P0** (urgent request).  
4. **If all are false**, default to P3.  

## Cautions
- **Order of evaluation**: c → d → f. Prioritize the first true condition.  
- **Sender role (e)**: Not directly tied to priority unless overriding other conditions.  
- **Customer impact (b)**: Only relevant if c, d, or f are false.  
- **Deadline (d)**: Overrides P3 if combined with urgent request (f).  

Current observations and environment feedback always override this skill.