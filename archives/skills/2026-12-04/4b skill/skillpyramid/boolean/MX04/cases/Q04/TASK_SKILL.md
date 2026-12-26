# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority based on service failure, customer impact, workaround availability, and executive sender status.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), and d (deadline) in order. If none apply, default to P3. Executive status (e) and urgent request (f) are secondary factors.

## Retrieved Lessons
- **MX-mx04-h01**: Executive status (e) overrides default priority when no other conditions are true.
- **MX-mx04-h06**: Service failure (a) always maps to P0, overriding other conditions.
- **MX-mx04-h10**: Executive status (e) takes precedence over other conditions.

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure (a is true).  
   - **Priority: P0** (highest urgency).  
   - **Skip remaining conditions** as a is the first true condition.  

2. **Check for customer impact (b)**: Customer's business is affected (b is true).  
   - **Not applicable** since a is already true.  

3. **Check for no workaround (c)**: Workaround is available (c is false).  
   - **Not applicable**.  

4. **Check for deadline (d)**: No deadline is mentioned (d is false).  
   - **Not applicable**.  

5. **Check for executive status (e)**: Sender is an executive (e is true).  
   - **Not applicable** since a is true.  

6. **Check for urgent request (f)**: Sender explicitly asks for urgent action (f is true).  
   - **Not applicable** since a is true.  

## Cautions
- **Order matters**: Conditions a, b, c, d are evaluated in sequence. The first true condition determines priority.  
- **Executive status (e)** only overrides default priority when no other conditions are true.  
- **Urgent request (f)** does not directly influence priority if a, b, c, or d are true.  
- **Default priority (P3)** applies only when none of the conditions a, b, c, d are true.  

Current observations and environment feedback always override this skill.