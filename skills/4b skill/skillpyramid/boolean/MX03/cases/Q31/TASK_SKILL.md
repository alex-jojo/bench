# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failures, business impact, workarounds, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Check if (customer's business is affected (b) AND no workaround (c)) OR deadline (d). If true, assign P0 (if d is true) or P2 (if (b AND c) is true).
3. Check if the sender is an executive (e) OR urgent request (f). If true, assign P0.
4. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx03-h14**: If no workaround (c) is true, assign P2.
- **MX-mx03-h19**: If deadline (d) is true and sender is executive (e), assign P0.
- **MX-mx03-h02**: If service failure (a) and urgent request (f) are true, assign P0.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - **False** (service is running normally).
2. **Check for (b AND c) OR d**:  
   - **b (customer's business affected)**: True (work is blocked).  
   - **c (no workaround)**: False (workaround is available).  
   - **d (deadline)**: True (delivery must be completed by 09:00 on November 10).  
   - **Condition 2 is true** (d is true). Assign **P0**.
3. **Check for e OR f**:  
   - **e (executive sender)**: False (sender is a project specialist).  
   - **f (urgent request)**: False (sender asks for usual schedule).  
   - **Condition 3 is false**.

## Cautions
- Always evaluate conditions in the specified order.  
- If a deadline (d) is true, prioritize it over other conditions unless the service failure (a) is critical.  
- The sender's role (e) and urgent request (f) only override if explicitly stated.  
- Current observations and environment feedback always override this skill.