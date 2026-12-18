# Email Priority Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign **P0**, **P1**, **P2**, or **P3** based on the first true condition from the ordered evaluation: (1) urgent request (f), (2) deadline (d), (3) service failure (a) or customer impact with no workaround (b AND c). Default to **P3** if all conditions are false.

## Possible Strategies
1. **Check for urgent request (f):** If the sender explicitly asks for urgent or immediate action, assign **P0**.
2. **Check for deadline (d):** If a deadline is stated, assign **P1**.
3. **Check for service failure (a) or customer impact with no workaround (b AND c):** If either is true, assign **P0**.
4. **Default to P3:** If none of the above conditions are met, assign **P3**.

## Retrieved Lessons
- **Service failure (a) or customer impact with no workaround (b AND c):** Use shared logic to trigger **P0**.
- **Urgent request (f):** Overrides other conditions if explicitly stated.
- **Deadline (d):** Assign **P1** if no higher-priority conditions are met.
- **Customer impact (b) and urgent request (f):** Only assign **P1** if **P0** conditions are explicitly false.

## Execution Checklist
1. **Check for urgent request (f):**  
   - Does the email explicitly state "urgent," "immediate," or similar?  
   - **Yes → Assign P0**  
   - **No → Proceed to next condition**

2. **Check for deadline (d):**  
   - Is there a stated deadline (e.g., "by Friday")?  
   - **Yes → Assign P1**  
   - **No → Proceed to next condition**

3. **Check for service failure (a) or customer impact with no workaround (b AND c):**  
   - Is there an explicit service failure (e.g., "system downtime")?  
   - Is the customer's business affected (b) and no workaround available (c)?  
   - **Yes → Assign P0**  
   - **No → Proceed to default**

4. **Default to P3:**  
   - If no conditions are met, assign **P3**.

## Cautions
- **Urgent request (f) always overrides other conditions** if explicitly stated.  
- **Service failure (a) and customer impact with no workaround (b AND c) must be explicitly confirmed** to trigger **P0**.  
- **Deadline (d) only triggers P1** if no higher-priority conditions are met.  
- **Default to P3** only if all conditions are false.  
- Ensure conditions are evaluated in order to avoid misclassification.  

Current observations and environment feedback always override this skill.