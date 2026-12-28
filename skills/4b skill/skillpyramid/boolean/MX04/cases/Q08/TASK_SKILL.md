# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six conditions: service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and explicit urgency (f). The first true condition dictates the priority; if none apply, use the default (P3).

## Possible Strategies
1. **Check service failure (a)**: If true, assign P0.  
2. **Check customer impact (b)**: If true, assign P1.  
3. **Check no workaround (c)**: If true, assign P2.  
4. **Check deadline (d)**: If explicitly stated, assign P0.  
5. **Check executive sender (e)**: If true, assign P0.  
6. **Check explicit urgency (f)**: If true, assign P0.  
7. **Default**: Assign P3 if none of the above conditions are true.

## Retrieved Lessons
- **MX-mx04-h10**: Service failure (a) → P0; customer impact (b) → P1; no workaround (c) → P2.  
- **MX-mx04-h17**: Default P3 if none of a-c apply.  
- **MX-mx04-h19**: Executive (e) overrides urgency (f) in priority hierarchy.  

## Execution Checklist
1. **Check for service failure (a)**:  
   - Is the email reporting a service failure?  
   - **Email**: "Internal processing service is running normally" → **False**.  

2. **Check for customer impact (b)**:  
   - Is the customer's business affected?  
   - **Email**: "Customer has confirmed their work is blocked" → **True**.  
   - **Priority**: P1.  

3. **Check for no workaround (c)**:  
   - Is a workaround unavailable?  
   - **Email**: "Workaround is available" → **False**.  

4. **Check for deadline (d)**:  
   - Is a deadline explicitly stated?  
   - **Email**: "No agreed deadline" → **False**.  

5. **Check for executive sender (e)**:  
   - Is the sender an executive?  
   - **Email**: "Project Specialist" → **False**.  

6. **Check for explicit urgency (f)**:  
   - Does the sender ask for urgent action?  
   - **Email**: "Follow the usual schedule" → **False**.  

## Cautions
- Conditions must be evaluated in strict order.  
- Executive status (e) and explicit urgency (f) are higher priority than deadlines (d) in conflict scenarios.  
- If multiple conditions are true, the first one in the order (a → b → c → d → e → f) determines the priority.  
- Always prioritize **a (service failure)** first. If **a** is false, check **b**, then **c**, then **d**, **e**, **f**, and default to **P3** if none apply.  

Current observations and environment feedback always override this skill.