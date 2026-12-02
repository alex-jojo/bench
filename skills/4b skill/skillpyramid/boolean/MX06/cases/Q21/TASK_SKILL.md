# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on predefined conditions related to service failures, customer impact, workarounds, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate the email's content against the six conditions in order (a, b, c, d, e, f). The first true condition determines the priority. If none are true, use the default (P3).

## Retrieved Lessons
- **MX-mx06-h15**: If the customer's business is affected (b) and no workaround is available (c), the priority is P1.
- **MX-mx06-h12**: A service failure (a) directly elevates the priority to P0.
- **MX-mx06-h06**: An executive sender (e) may influence the priority, but only if other conditions are not met.
- **MX-mx06-h20**: A service failure (a) with no customer impact (b) and no workaround (c) results in P1.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - This email states the service is running normally → **False**.

2. **Check if customer's business is affected (b)**: Is the customer's work blocked?  
   - The customer has confirmed their work is blocked → **True**.

3. **Check if no workaround is available (c)**: Is a workaround explicitly stated as unavailable?  
   - The email confirms a workaround is available → **False**.

4. **Check for a stated deadline (d)**: Is a deadline explicitly mentioned?  
   - No delivery date or deadline is agreed upon → **False**.

5. **Check if sender is an executive (e)**: Is the sender an executive?  
   - The sender is the Chief Operating Officer → **True**.

6. **Check for explicit urgent request (f)**: Is there a direct request for immediate action?  
   - The email asks to follow the usual schedule → **False**.

**First true condition**: **b (customer's business is affected)** → **P1**.

## Cautions
- Conditions must be evaluated in strict order. Even if multiple conditions are true, the first one takes precedence.
- Ensure factual accuracy of each condition's presence in the email content.
- The default (P3) applies only if none of the conditions are met.