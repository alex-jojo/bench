# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating urgency, service failure, business impact, and sender role in a structured order.

## Possible Strategies
1. **Check for explicit urgency** (f): If the sender requests immediate action ("urgent", "immediately", etc.), prioritize **P0** regardless of other factors.
2. **Evaluate service failure** (a): If a service failure is reported without urgency, check if the customer's business is affected (b) or a workaround exists (c).
3. **Assess business impact** (b): If the customer's work is blocked, prioritize **P1** unless overridden by higher-priority conditions.
4. **Default to P3**: If no conditions apply, assign the lowest priority.

## Retrieved Lessons
- **Explicit urgency (f)** always triggers **P0** (MX-mx07-h20). 
- **Service failure (a)** with no workaround (c) or business impact (b) maps to **P1** (MX-mx07-h19). 
- **Business impact (b)** without urgency or deadlines defaults to **P1** (MX-mx07-h10). 
- **Executive sender (e)** or deadlines (d) only override priorities if higher-priority conditions (f, a, b) are false (MX-mx07-h13).

## Execution Checklist
1. **Check for explicit urgency** (f):  
   - Does the email contain "urgent", "immediately", or "act now"?  
   - If **yes**, assign **P0** and stop evaluation.  

2. **Check service failure (a) and business impact (b)**:  
   - Is there a reported service failure?  
   - Is the customer's work blocked?  
   - If **both a and b are true**, assign **P0** (overrides all other factors).  

3. **Check for business impact (b) or no workaround (c)**:  
   - Is the customer's work blocked?  
   - Is a workaround unavailable?  
   - If **b or c is true**, assign **P1**.  

4. **Check for executive sender (e) or deadline (d)**:  
   - Is the sender an executive?  
   - Is a deadline stated?  
   - If **e or d is true**, assign **P2**.  

5. **Default**:  
   - If no conditions apply, assign **P3**.  

## Cautions
- **Prioritize f over all other factors**: Explicit urgency (f) always overrides service failures (a), business impact (b), or deadlines (d). 
- **Avoid misinterpreting vague terms**: Words like "urgent" must be explicitly stated to trigger f. 
- **Verify all six facts (a-f)**: Ensure each condition is evaluated independently and uniquely mapped to its priority. 

Current observations and environment feedback always override this skill.