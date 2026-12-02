# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six conditions: service failure, customer impact, workaround availability, deadline, sender role, and urgency request.

## Possible Strategies
Evaluate the email against six conditions in order of priority. The first true condition determines the priority. If none of the three primary conditions (a, b, c) are true, check the default conditions (d, e, f).

## Retrieved Lessons
- **MX-mx03-h01**: Executive role (e = true) and no urgent request (f = false) result in P1 if no other conditions apply.
- **MX-mx03-h04**: No workaround (c = true) maps to P1, but this case has a workaround (c = false).
- **MX-mx03-h18**: A deadline (d = true) triggers P1, but customer impact (b = true) overrides it.
- **MX-mx03-h09**: Service failure (a = false) and customer impact (b = true) result in P1.
- **MX-mx03-h15**: Service failure (a = true) and no workaround (c = true) would trigger P0, but this case has a workaround (c = false).

## Execution Checklist
1. **Check for service failure (a)**: Is the internal service running normally?  
   - **False** (service is confirmed normal).
2. **Check for customer impact (b)**: Is the customer's business affected?  
   - **True** (customer confirmed work is blocked).
3. **Check for workaround unavailability (c)**: Is no workaround available?  
   - **False** (workaround is available).
4. **Check for deadline (d)**: Is a deadline explicitly stated?  
   - **True** (delivery must be completed by 09:00 on November 10).
5. **Check for sender role (e)**: Is the sender an executive?  
   - **True** (COO, Yue Lin).
6. **Check for urgency request (f)**: Is urgent action explicitly requested?  
   - **False** (email requests to follow the usual schedule).

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- A deadline (d) or executive role (e) alone does not override the first true condition.  
- If a deadline is near (e.g., within 24 hours), the priority may escalate to P0, but this case has a 11-day deadline, so P1 is appropriate.  
- Always verify the email's content for explicit statements about urgency, deadlines, or customer impact.