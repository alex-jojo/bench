# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, and deadline conditions.

## Possible Strategies
Evaluate the email for service failure (a), customer impact (b), and workaround availability (c) in order. If none apply, check for a deadline (d). Use the first true condition or default (P3) if all are false.

## Retrieved Lessons
- **MX-mx06-h15**: If customer's business is affected (b) and no workaround is available (c), priority is P1.
- **MX-mx06-h12**: Service failure (a) takes precedence, leading to P0. Deadline (d) is only relevant if a is false.
- **MX-mx06-h04**: Deadline (d) or urgent request (f) override other factors, leading to P0.
- **MX-mx06-h18**: Executive involvement (e) and urgent request (f) influence priority when service failure (a) is false.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - Current email: **False** (service is running normally).

2. **Check for customer impact (b)**: Is the customer's business affected?  
   - Current email: **True** (customer's work is blocked).

3. **Check for no workaround (c)**: Is no workaround available?  
   - Current email: **False** (workaround is available).

4. **Check for deadline (d)**: Is a deadline stated?  
   - Current email: **True** (delivery must be completed by 09:00 on November 10).

5. **Check for executive (e)**: Is the sender an executive?  
   - Current email: **True** (Chief Operating Officer).

6. **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - Current email: **True** ("This is urgent. Please act immediately").

## Cautions
- Conditions a, b, c must be evaluated in order.  
- Deadline (d) and urgent request (f) are not part of the three conditions but may influence the default (P3).  
- If a deadline (d) or urgent request (f) is present, prioritize P0 unless overridden by other factors.  
- Ensure all facts are evaluated against the current email's content, not prior examples.