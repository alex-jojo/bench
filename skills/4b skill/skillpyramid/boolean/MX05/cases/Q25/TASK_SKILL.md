# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email's content against the following conditions in order:  
1. **Service Failure (a)**: Does the email report a service failure?  
2. **Customer Impact (b)**: Is the customer's business affected?  
3. **No Workaround (c)**: Is there no workaround available?  
4. **Deadline (d)**: Does the email state a deadline for completion?  
5. **Executive Sender (e)**: Is the sender an executive?  
6. **Urgent Request (f)**: Does the sender explicitly ask for urgent or immediate action?  

If none of the conditions are true, default to P3.

## Retrieved Lessons
- **No Workaround (c)**: If true, priority is P2 (e.g., MX-mx05-h06).  
- **Deadline (d)**: If true, priority is P3 (e.g., MX-mx05-h19).  
- **Service Failure (a)**: If true, priority is P0 (e.g., MX-mx05-h16).  
- **Customer Impact (b)**: If true, priority is P1 (e.g., MX-mx05-h16).  
- **Executive Sender (e)**: If true, priority is P0 (e.g., MX-mx05-h09).  
- **Urgent Request (f)**: If true, priority is P1 (e.g., MX-mx05-h09).  

## Execution Checklist
1. **Check for Service Failure (a)**:  
   - If true → **P0** (most urgent).  
2. **Check for Customer Impact (b)**:  
   - If true → **P1** (less urgent than P0).  
3. **Check for No Workaround (c)**:  
   - If true → **P2** (least urgent than P0/P1).  
4. **Check for Deadline (d)**:  
   - If true → **P3** (least urgent).  
5. **Check for Executive Sender (e)**:  
   - If true → **P0** (overrides other conditions if applicable).  
6. **Check for Urgent Request (f)**:  
   - If true → **P1** (overrides other conditions if applicable).  

If none of the conditions are true, default to **P3**.

## Cautions
- **Order Matters**: Conditions must be evaluated in the specified order (a → b → c → d → e → f).  
- **Deadline (d)** and **Executive (e)** may override other conditions if they are true.  
- **No Workaround (c)** takes precedence over service failure (a) if both are true.  
- **Urgent Request (f)** overrides service failure (a) if no deadline (d) is set.  
- Always prioritize the first true condition in the sequence.  

Current observations and environment feedback always override this skill.