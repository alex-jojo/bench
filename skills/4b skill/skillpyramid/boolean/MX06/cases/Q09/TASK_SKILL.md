# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on predefined conditions related to service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email's content against the six conditions in strict order (a, b, c, d, e, f). The first true condition determines the priority. If no conditions are met, default to P3.

## Retrieved Lessons
- **Service failure (a)** takes precedence over all other conditions. If reported, the priority is **P0**.
- **Customer impact (b)** is only relevant if a is false. If true, the priority is **P1**.
- **No workaround (c)** is only relevant if a and b are false. If true, the priority is **P2**.
- **Deadline (d)** is only relevant if a, b, and c are false. If true, the priority is **P1**.
- **Executive sender (e)** is only relevant if a, b, c, and d are false. If true, the priority is **P2**.
- **Urgent request (f)** is only relevant if a, b, c, d, and e are false. If true, the priority is **P0**.

## Execution Checklist
1. **Check for service failure (a):** Does the email report a service failure?  
   - Yes → **P0** (priority determined by a).  
   - No → Proceed to next condition.  

2. **Check for customer impact (b):** Is the customer's business affected?  
   - Yes → **P1** (if a is false).  
   - No → Proceed to next condition.  

3. **Check for no workaround (c):** Is no workaround available?  
   - Yes → **P2** (if a and b are false).  
   - No → Proceed to next condition.  

4. **Check for deadline (d):** Is a deadline stated?  
   - Yes → **P1** (if a, b, and c are false).  
   - No → Proceed to next condition.  

5. **Check for executive sender (e):** Is the sender an executive?  
   - Yes → **P2** (if a, b, c, and d are false).  
   - No → Proceed to next condition.  

6. **Check for urgent request (f):** Does the sender explicitly ask for urgent action?  
   - Yes → **P0** (if a, b, c, d, and e are false).  
   - No → Default to **P3**.

## Cautions
- **Order matters:** Conditions must be evaluated in strict sequence (a → b → c → d → e → f).  
- **Deadline (d) and urgent request (f) only override if a, b, c are false.**  
- **Executive status (e) only overrides if a, b, c, d are false.**  
- **Customer impact (b) and no workaround (c) are only relevant if a is false.**  
- **Current observations and environment feedback always override this skill.**