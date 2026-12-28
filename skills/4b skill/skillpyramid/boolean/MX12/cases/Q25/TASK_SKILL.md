# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, and deadline conditions.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P1.
3. If neither a nor b, check if no workaround is available (c). If true, assign P2.
4. If none of the above, default to P3.

## Retrieved Lessons
- **Service failure (a)** takes precedence over other factors. A confirmed service failure (e.g., "internal processing service has failed") directly maps to P0 (MX-mx12-h18).
- **Deadline (d)** is part of the default (P3) but only applies if a, b, or c are false. In this case, a is true, so d is irrelevant.
- **Customer impact (b)** is overridden by a service failure (a). Even if the customer's work is blocked, a service failure (a) dictates P0 (MX-mx12-h18).
- **No workaround (c)** is only relevant if a or b are false. Here, a is true, so c is irrelevant.

## Execution Checklist
1. **Check for service failure (a):**  
   - "Internal processing service has failed" → **True** (a is true).  
   - **Priority: P0** (service failure overrides all other factors).

2. **Check for customer impact (b):**  
   - "Customer's work is blocked" → **True** (b is true).  
   - **Note:** b is overridden by a (service failure), so P0 remains.

3. **Check for no workaround (c):**  
   - "No workaround available" → **True** (c is true).  
   - **Note:** c is overridden by a, so P0 remains.

4. **Check for deadline (d):**  
   - "Delivery must be completed by 09:00 on November 10" → **True** (d is true).  
   - **Note:** d is part of the default (P3) but is irrelevant here because a is true.

5. **Check if sender is executive (e):**  
   - Sender is a "Project Specialist" → **False** (e is false).  
   - **Note:** e does not override a.

6. **Check if sender requests urgent action (f):**  
   - "Please follow up on the usual schedule" → **False** (f is false).  
   - **Note:** f does not override a.

## Cautions
- Always evaluate conditions in strict order: a > b > c.  
- Service failure (a) is the highest priority and overrides all other factors.  
- Deadlines (d) and executive status (e) only matter if a, b, or c are false.  
- If the email includes a deadline (d) but no service failure (a), default to P3 unless other conditions apply.  
- The sender's role (e) or explicit request for usual schedule (f) do not override a service failure (a).  

Current observations and environment feedback always override this skill.