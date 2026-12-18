# Email Priority Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign **P0, P1, P2, or P3** based on the first true condition from the ordered evaluation of service failure (a), customer impact with no workaround (b AND c), deadline (d), and default based on executive sender (e) or urgent request (f).

## Possible Strategies
1. **Check for service failure (a):** If the email explicitly states a service failure, assign **P0** immediately.
2. **Check for customer impact and no workaround (b AND c):** If the customer's business is affected and no workaround exists, assign **P0**.
3. **Check for a stated deadline (d):** If a deadline is mentioned, assign **P1**.
4. **Default to executive sender (e) or urgent request (f):** If none of the above, evaluate:
   - If the sender is an executive (e), assign **P1**.
   - If an urgent request is explicitly stated (f), assign **P2**.
   - If neither, assign **P3**.

## Retrieved Lessons
- **Service failure (a) always overrides other conditions.**
- **Customer impact with no workaround (b AND c) triggers P0.**
- **Deadline (d) triggers P1.**
- **Executive sender (e) or urgent request (f) triggers P1 or P2.**

## Execution Checklist
1. **Check for service failure (a):**  
   - Does the email explicitly state a service failure (e.g., "system downtime")?  
   - If **yes**, assign **P0** and stop evaluation.  

2. **Check for customer impact and no workaround (b AND c):**  
   - Is the customer's business affected (b)?  
   - Is no workaround available (c)?  
   - If **both are true**, assign **P0** and stop evaluation.  

3. **Check for a stated deadline (d):**  
   - Is there a deadline mentioned (e.g., "complete by Friday")?  
   - If **yes**, assign **P1** and stop evaluation.  

4. **Default to executive sender (e) or urgent request (f):**  
   - Is the sender an executive (e)?  
     - If **yes**, assign **P1**.  
   - Is there an explicit urgent request (f)?  
     - If **yes**, assign **P2**.  
   - If neither, assign **P3**.

## Cautions
- **Service failure (a) and customer impact with no workaround (b AND c) always override other conditions.**
- **Urgent requests (f) only trigger P2 if no higher-priority conditions are met.**
- **Do not assign P0 unless a or b AND c are explicitly met.**
- **Executive sender (e) and urgent request (f) only override if part of higher-priority conditions.**

Current observations and environment feedback always override this skill.