# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If none of the above, check for a deadline (d), sender as executive (e), or urgent request (f). If any are true, assign P0 or P1 based on priority hierarchy. If none, assign P3.

## Retrieved Lessons
- **Condition c (no workaround)** maps to **P2** when true (MX-mx11-h02).
- **Condition f (urgent request)** is only prioritized if **c** is false (MX-mx11-h13).
- **Executive role (e)** and **deadline (d)** do not override **c** when true (MX-mx11-h08).

## Execution Checklist
1. **Check a (service failure):** Is the service failure reported?  
   - **False** (service is running normally).
2. **Check b (customer affected):** Is the customer's business affected?  
   - **False** (customer confirms work is unaffected).
3. **Check c (no workaround):** Is no workaround available?  
   - **True** ("There is currently no workaround available").
4. **Assign priority based on first true condition:**  
   - **c** is true → **P2**.
5. **Verify other conditions (d, e, f):**  
   - **d (deadline):** No deadline mentioned → false.  
   - **e (executive):** Sender is a Project Specialist → false.  
   - **f (urgent request):** Request to follow usual schedule → false.

## Cautions
- Conditions must be evaluated in strict order (a → b → c).  
- **c (no workaround)** overrides **f (urgent request)** if both are true.  
- Default (P3) applies only when all three conditions (a, b, c) are false.  
- Always prioritize the first true condition in the hierarchy.  
- Current observations and environment feedback always override this skill.