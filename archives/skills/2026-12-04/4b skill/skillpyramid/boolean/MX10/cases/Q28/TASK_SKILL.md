# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, and other predefined conditions.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), and c (workaround availability) in order. The first true condition determines the priority. If none are true, use the default (P3).

## Retrieved Lessons
- **MX-mx10-h14**: Service failure (a) with no workaround (c) → P0. 
- **MX-mx10-h13**: Service failure (a) and customer impact (b) → P1. 
- **MX-mx10-h04**: Service failure (a) with workaround available (c false) → P0. 
- **MX-mx10-h20**: No workaround (c) → P0. 

## Execution Checklist
1. **Check for service failure (a)**: Does the email report a service failure?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  

2. **Check for customer impact (b)**: Is the customer's business affected?  
   - Yes → Assign **P1** (if no deadline or urgent request) or **P2** (if deadline/urgent request).  
   - No → Proceed to next condition.  

3. **Check for no workaround (c)**: Is no workaround available?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  

4. **Default (P3)**: If none of the above conditions are true, assign **P3**.  

## Cautions
- Conditions are evaluated in strict order (a → b → c).  
- Other factors like deadlines (d) or executive status (e) are not part of the three conditions but may influence the outcome if they are part of the conditions.  
- Always prioritize **P0** if a service failure (a) is confirmed, regardless of other factors.  
- If a workaround is available (c false) but service failure (a) is true, **P0** remains the priority.  
- The sender's role (e) or explicit urgency (f) do not override the first true condition in the ordered sequence.  

Current observations and environment feedback always override this skill.