# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on conditions related to service failures, business impact, workarounds, deadlines, sender roles, and urgent requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer business impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition determines the priority. If none apply, use the default.

## Retrieved Lessons
- **MX-mx03-h14**: If no workaround is available (c), prioritize P2.
- **MX-mx03-h19**: If a deadline (d) and sender is an executive (e), prioritize P0.
- **MX-mx03-h02**: If service failure (a) and business impact (b), prioritize P0.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - This email states the service is running normally → **a = false**.

2. **Check for (b AND c) OR d**:  
   - **b** (customer business affected): The customer's work is blocked → **b = true**.  
   - **c** (no workaround): A workaround is available → **c = false**.  
   - **d** (deadline): Delivery must be completed by 09:00 on November 10 → **d = true**.  
   - Since **d** is true, this condition is **true** → **Priority = P0**.

3. **Check for e (executive sender)**:  
   - Sender is a Chief Operating Officer (executive) → **e = true**.  
   - However, this is already covered by condition 2.

4. **Check for f (urgent request)**:  
   - Email requests to follow the usual schedule → **f = false**.

## Cautions
- Ensure conditions are evaluated in order.  
- Avoid assuming facts not explicitly stated in the email.  
- If a deadline (d) is present, it takes precedence over other conditions unless explicitly overridden.  
- The sender's role (e) is only relevant if no other conditions apply.  
- The email's explicit request to follow the usual schedule (f = false) negates urgent action requests.  
- The customer's business being affected (b = true) is only relevant if combined with a workaround (c = true), which is not the case here.  

Current observations and environment feedback always override this skill.