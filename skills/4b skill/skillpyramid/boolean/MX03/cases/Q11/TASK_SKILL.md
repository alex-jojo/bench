# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If no service failure, check for a deadline (d) or urgent request (f). If true, assign P0.
3. If no service failure or deadline/urgent request, check if the sender is an executive (e). If true, assign P1.
4. If none of the above, default to P3.

## Retrieved Lessons
- **Service failure (a)** is the highest priority (P0) even if the customer is unaffected or a workaround exists.
- **Urgent request (f)** overrides other factors only if service failure (a) is not true.
- **Executive sender (e)** triggers P1 if no higher-priority conditions are met.

## Execution Checklist
1. **Check for service failure (a):**  
   - "Internal processing service has failed" → **True** → Assign **P0**.
2. **Check for deadline (d) or urgent request (f):**  
   - No deadline mentioned, but "This is urgent" → **True** (f). However, since **a** is already true, this step is skipped.
3. **Check sender role (e):**  
   - Sender is a Project Specialist → **False**.
4. **Default to P3:**  
   - No conditions met → **Not applicable** (a is true).

## Cautions
- Always evaluate conditions in order: **a → d → e**. 
- If **a** is true, prioritize **P0** regardless of other factors.
- If **f** is true but **a** is also true, **a** takes precedence.
- Ensure the email's content is interpreted strictly based on the provided facts, not external assumptions.