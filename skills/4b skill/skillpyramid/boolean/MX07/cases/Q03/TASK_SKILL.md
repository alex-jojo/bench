# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority of an email based on six conditions: service failure, customer impact, workaround availability, deadline, sender role, and urgency request.

## Possible Strategies
Evaluate the email against six conditions (a, b, c, d, e, f) in order. The first true condition determines the priority. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx07-h05**: If the customer's business is affected (b), assign P1.
- **MX-mx07-h04**: If no workaround is available (c), assign P2.
- **MX-mx07-h08**: If a deadline (d) or executive sender (e) is present, prioritize accordingly.
- **MX-mx07-h20**: Service failure (a) takes precedence over other conditions.

## Execution Checklist
1. **Check for service failure (a)**: The internal processing service has failed → **True**.  
   - **Priority: P0** (highest priority due to service failure).  
2. **Customer's business affected (b)**: Customer confirmed unaffected → **False**.  
3. **No workaround available (c)**: Workaround is available → **False**.  
4. **Deadline (d)**: Delivery must be completed by 09:00 on November 10 → **True**.  
   - However, service failure (a) is the first true condition, so deadline is secondary.  
5. **Sender is executive (e)**: Sender is COO → **True**.  
   - Executive status does not override service failure (a).  
6. **Urgent request (f)**: Sender requests to follow usual schedule → **False**.  

## Cautions
- **Service failure (a)** always takes precedence over other conditions.  
- **Deadline (d)** and **executive status (e)** only apply if no service failure is reported.  
- **Customer impact (b)** is only relevant if the customer's business is affected.  
- **No workaround (c)** is a lower priority than service failure (a) or deadlines (d).  

Current observations and environment feedback always override this skill.