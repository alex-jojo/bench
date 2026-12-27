# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six factual conditions: service failure, customer impact, workaround availability, deadline, sender role, and urgency.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if (customer impact AND no workaround) OR deadline is true. If true, assign P0 or P1 based on condition order.
3. If not, check if the sender is an executive (e). If true, assign P1.
4. If not, check if the sender explicitly asks for urgent action (f). If true, assign P1.
5. If none apply, assign P3.

## Retrieved Lessons
- **Deadline (d)** overrides other conditions when true (MX-mx03-h19).
- **Customer impact (b)** and **no workaround (c)** together trigger P0 if a deadline (d) is also present (MX-mx03-h02).
- **Executive sender (e)** and **urgent request (f)** elevate priority but are secondary to deadlines (MX-mx03-h19).
- **No workaround (c)** alone does not trigger P0 unless combined with customer impact (b) or deadline (d) (MX-mx03-h04).

## Execution Checklist
1. **Check for service failure (a):** Is the email reporting a service failure?  
   - This email: **False** (service is confirmed normal).

2. **Check for (b AND c) OR d:**  
   - **b (customer impact):** True (customer work blocked).  
   - **c (no workaround):** False (workaround available).  
   - **d (deadline):** True (delivery by 09:00 on Nov 10).  
   - **Condition 2 is true** (d is true).  
   - **Priority: P0** (deadline takes precedence).

3. **Check for executive sender (e):**  
   - Sender is COO (executive). **True**, but condition 2 already applies.

4. **Check for urgent request (f):**  
   - Sender says "This is urgent. Please act immediately." **True**, but condition 2 already applies.

## Cautions
- Always evaluate conditions in order. Deadlines (d) override other conditions when true.
- If both service failure (a) and deadline (d) are true, prioritize the deadline (d) as per condition 2.
- Executive sender (e) and urgent request (f) are secondary to deadlines (d) in this framework.
- Current observations and environment feedback always override this skill.