# Email Priority Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify an email's priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email against the six conditions in order: a (service failure), b (customer impact), c (workaround), then d (deadline), e (executive), f (urgent request). The first true condition determines the priority. If none apply, use the default (P3).

## Retrieved Lessons
- **a (service failure)** takes precedence over other conditions. If true, priority is P0 unless overridden by a deadline or executive request.
- **d (deadline)** and **f (urgent request)** override a if both are true.
- **b (customer impact)** and **c (workaround)** are only relevant if a is false.
- **e (executive)** increases urgency but only if a and d are false.

## Execution Checklist
1. Check if **a (service failure)** is true:  
   - "Internal processing service has failed" → **a = true**.  
   - **Priority = P0** (service failure takes precedence).  

2. Verify **b (customer's business is affected)**:  
   - "Customer has confirmed work is blocked" → **b = true**.  
   - However, **a is already true**, so this is irrelevant.  

3. Confirm **c (no workaround available)**:  
   - "Workaround is available" → **c = false**.  
   - No impact on priority since a is true.  

4. Check **d (deadline)**:  
   - "Delivery must be completed by 09:00 on November 10" → **d = true**.  
   - **a is true**, so deadline does not override.  

5. Check **e (executive)**:  
   - Sender is a **Project Specialist** → **e = false**.  

6. Check **f (urgent request)**:  
   - "This is urgent. Please act immediately" → **f = true**.  
   - **a is true**, so urgent request does not override.  

## Cautions
- **a (service failure)** always takes precedence over other conditions.  
- If **a is false** but **d or f is true**, prioritize based on deadline or urgency.  
- **Executive (e)** only affects priority if a and d are false.  
- The default (P3) applies only if none of the conditions are true.  

Current observations and environment feedback always override this skill.