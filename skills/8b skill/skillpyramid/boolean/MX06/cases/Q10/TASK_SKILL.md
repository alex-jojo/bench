# Email Priority Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority as P0, P1, P2, or P3 based on service failure, customer impact, deadlines, executive sender, and urgency.

## Possible Strategies
1. **Check for service failure (a):** If the email explicitly states a service failure, assign **P0** immediately.
2. **Check for customer impact and no workaround (b AND c):** If the customer's business is affected and no workaround exists, assign **P0**.
3. **Check for explicit deadline (d):** If a deadline is stated, assign **P0** (overrides other conditions).
4. **Check for executive sender (e) or urgent request (f):** If the sender is an executive or explicitly asks for urgent action, assign **P1**.
5. **Default:** If none of the above, assign **P3**.

## Retrieved Lessons
- **Service failure (a):** Assign P0 if explicitly stated (e.g., "system downtime").
- **Customer impact + no workaround (b AND c):** Assign P0 if both conditions are met (e.g., "customer work blocked" and "no workaround available").
- **Deadline (d):** Assign P0 if a deadline is explicitly stated (e.g., "must be completed by 09:00 on November 10").
- **Executive sender (e) or urgent request (f):** Assign P1 if either condition is met (e.g., "executive sender" or "act immediately").
- **Default (P3):** Assign P3 if none of the above conditions are met.

## Execution Checklist
- **Check condition a (service failure):** Is the email explicitly reporting a service failure?  
  - If **yes**, assign **P0**.
- **Check condition b AND c (customer impact + no workaround):** Is the customer's business affected and is no workaround available?  
  - If **yes**, assign **P0**.
- **Check condition d (deadline):** Is there an explicitly stated deadline?  
  - If **yes**, assign **P0**.
- **Check condition e OR f (executive sender/urgent request):** Is the sender an executive or is there an explicit urgent request?  
  - If **yes**, assign **P1**.
- **Default:** If none of the above, assign **P3**.

## Cautions
- **Condition order is critical:** Service failure (a) and customer impact + no workaround (b AND c) always override deadlines (d), executives (e), and urgency (f).
- **Avoid P2 unless explicitly required:** The policy does not mention P2 as a default, so only use it if the task structure explicitly requires it.
- **Explicitness matters:** Do not assume service failure or urgency unless explicitly stated in the email.

Current observations and environment feedback always override this skill.