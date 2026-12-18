# Email Priority Assignment Criteria

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on six contextual facts: service failure (a), customer impact (b), workaround availability (c), deadline (d), executive sender (e), and urgent request (f).

## Possible Strategies
1. **Check for service failure (a):** If explicitly stated, assign **P0** immediately.
2. **Check for customer impact (b) and no workaround (c):** If both are true, assign **P0**.
3. **Evaluate default conditions (d, e, or f):** 
   - If deadline (d) is present, assign **P1**.
   - If no workaround (c) or executive sender (e), assign **P2**.
   - If urgent request (f) is explicitly stated, assign **P1**.
4. **Default:** If none of the above, assign **P3**.

## Retrieved Lessons
- **Service failure (a):** Explicitly stated service failures trigger **P0** (priority-assignment-service-failure).
- **Customer impact (b) and no workaround (c):** Combined conditions trigger **P0** (priority-assignment-service-failure).
- **Executive sender (e):** Alone, this triggers **P2** (service-failure-p0).
- **Urgent request (f):** Explicit requests for urgent action trigger **P1** (mx-mx06-h11).
- **Deadline (d):** Stated deadlines trigger **P1** (service-failure-p0).

## Execution Checklist
1. **Check for service failure (a):** 
   - Is the email explicitly stating a service failure (e.g., "system downtime")?
   - If yes, assign **P0**.
2. **Check for customer impact (b) and no workaround (c):**
   - Is the customer's business affected (e.g., "work is blocked")?
   - Is a workaround unavailable?
   - If both are true, assign **P0**.
3. **Evaluate default conditions (d, e, or f):**
   - Is there a stated deadline (e.g., "delivery date")?
     - If yes, assign **P1**.
   - Is a workaround unavailable (c) or is the sender an executive (e)?
     - If yes, assign **P2**.
   - Is there an explicit urgent request (e.g., "immediate action required")?
     - If yes, assign **P1**.
4. **Default:** If none of the above conditions are met, assign **P3**.

## Cautions
- **Ambiguous conditions:** Avoid assigning **P0** unless service failure (a) or (b AND c) are explicitly confirmed.
- **Default priority (P3):** Only assign if no critical factors (a, b, c, d, e, f) are present.
- **Executive sender (e):** Alone, this triggers **P2**, not **P0**.
- **Urgent request (f):** Only triggers **P1** if explicitly stated, not implied.

Current observations and environment feedback always override this skill.