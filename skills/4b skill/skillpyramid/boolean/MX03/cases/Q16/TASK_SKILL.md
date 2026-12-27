# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email (P0-P3) based on six conditions: service failure, customer business impact, no workaround, deadline, executive sender, and urgent request.

## Possible Strategies
Evaluate the email against six conditions in order of precedence: service failure (a), (customer business impact AND no workaround) OR deadline (d), and executive sender OR urgent request (f). The first true condition determines the priority. If none are true, use the default (P3).

## Retrieved Lessons
- **MX-mx03-h14**: If no workaround (c) is true, prioritize P2.
- **MX-mx03-h19**: If a deadline (d) is true, prioritize P0.
- **MX-mx03-h02**: If service failure (a) is true, prioritize P0 (but feedback may override).
- **MX-mx03-h09**: If service failure (a) is true and customer is unaffected (b is false), prioritize P2.
- **MX-mx03-h08**: If both service failure (a) and deadline (d) are true, prioritize P0 if deadline is critical.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - **False** (service is running normally).

2. **Check for (b AND c) OR d**: Is the customer's business affected and no workaround available, or is there a deadline?  
   - **False** (customer is affected, but workaround is available; no deadline).

3. **Check for e OR f**: Is the sender an executive or is there an urgent request?  
   - **True** (urgent request is explicitly stated).

4. **Default (P3)**: If no conditions are true, default to P3.

## Cautions
- Conditions must be evaluated in strict order.  
- Urgent requests (f) and deadlines (d) can override other conditions if true.  
- Feedback may override condition-based priority assignments.  
- Ensure all facts are correctly mapped to the conditions.  

Current observations and environment feedback always override this skill.