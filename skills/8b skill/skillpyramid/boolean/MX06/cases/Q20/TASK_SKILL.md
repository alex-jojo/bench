# Email Priority Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign **P0**, **P1**, **P2**, or **P3** priority based on the first true condition in the ordered evaluation of service failure (a), customer impact with no workaround (b AND c), deadline/urgency (d OR e OR f).

## Possible Strategies
1. **Check for service failure (a):** If the email explicitly states a service failure, assign **P0** immediately.
2. **Check for customer impact and no workaround (b AND c):** If the customer's business is affected and no workaround exists, assign **P0**.
3. **Check for deadline (d), executive sender (e), or urgent request (f):** If any of these are true, assign **P1** for deadline/urgency, **P2** for executive sender, or **P0** for explicit urgent request.
4. **Default:** If none of the above, assign **P3**.

## Retrieved Lessons
- **Service failure (a) always overrides other conditions.** If explicitly stated, prioritize **P0**.
- **Deadline (d) only triggers P0 if no higher-priority conditions are met.** For example, if a deadline exists but service failure is also reported, **P0** is still assigned.
- **Urgent requests (f) are secondary to service failure (a) and customer impact with no workaround (b AND c).** If these are false, urgent requests may elevate priority to **P1** or **P2**.

## Execution Checklist
1. **Check for service failure (a):**  
   - Does the email explicitly mention a service failure (e.g., "internal processing service has failed")?  
   - If **yes**, assign **P0** and stop evaluation.  

2. **Check for customer impact and no workaround (b AND c):**  
   - Is the customer's business affected (e.g., "work is blocked")?  
   - Is a workaround unavailable (e.g., "no workaround is available")?  
   - If **both are true**, assign **P0** and stop evaluation.  

3. **Check for deadline (d), executive sender (e), or urgent request (f):**  
   - Does the email state a deadline (e.g., "delivery must be completed by 09:00 on November 10")?  
   - Is the sender an executive (e.g., "sender role = executive")?  
   - Does the email explicitly request urgent action (e.g., "act immediately")?  
   - If **any are true**:  
     - **Deadline (d)** → Assign **P1**.  
     - **Executive sender (e)** → Assign **P2**.  
     - **Urgent request (f)** → Assign **P0** (overrides lower conditions).  

4. **Default:**  
   - If no conditions are met, assign **P3**.

## Cautions
- **Service failure (a) always takes precedence** over deadlines (d), urgency (f), or customer impact (b) without no workaround (c).  
- **Deadline (d) only triggers P0 if no higher-priority conditions are met** (e.g., if service failure is also reported).  
- **Urgent requests (f) are secondary** to service failure (a) and customer impact with no workaround (b AND c).  
- **Executive sender (e) and urgent request (f) only override if part of higher-priority conditions** (e.g., if no service failure or customer impact with no workaround is present).  

Current observations and environment feedback always override this skill.