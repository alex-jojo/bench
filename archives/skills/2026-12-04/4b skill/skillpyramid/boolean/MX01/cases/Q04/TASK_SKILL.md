# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## Possible Strategies
Evaluate the email content against the six conditions (a, b, c, d, e, f) in sequence. The first true condition determines the priority. If none are true, default to P3.

## Retrieved Lessons
- **MX-mx01-priority-determination**: Uses a, b, c, d, e, f in ordered conditions to assign priorities. Conditions are evaluated strictly in sequence (a → b → c → d → e → f).

## Execution Checklist
1. **Check condition a (Service failure)**:  
   - The email reports a service failure (internal processing service failed).  
   - **Result**: True → Assign **P0**.  

2. **Check condition b (Customer's business affected)**:  
   - Customer confirmed work is blocked.  
   - **Result**: True, but **a takes precedence** (P0 is already assigned).  

3. **Check condition c (No workaround available)**:  
   - A workaround is available.  
   - **Result**: False.  

4. **Check condition d (Deadline)**:  
   - No deadline agreed.  
   - **Result**: False.  

5. **Check condition e (Executive sender)**:  
   - Sender is a COO (executive).  
   - **Result**: True, but **a takes precedence** (P0 is already assigned).  

6. **Check condition f (Urgent request)**:  
   - "This is urgent. Please act immediately..."  
   - **Result**: True, but **a takes precedence** (P0 is already assigned).  

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).  
- Deadlines (d) and urgent requests (f) override lower-priority conditions **only if they are the first true condition**.  
- Default (P3) applies only when none of the conditions are true.  
- Ensure each fact is used exactly once across conditions.  

Current observations and environment feedback always override this skill.