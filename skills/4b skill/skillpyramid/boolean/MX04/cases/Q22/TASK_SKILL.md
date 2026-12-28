# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in order: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request). Assign priority based on the first true condition. If none are true, use the default (d, e, f).

## Retrieved Lessons
- **MX-mx04-h12**: Customer impact (b) overrides workaround (c) when service failure (a) is false.
- **MX-mx04-h19**: Executive role (e) takes precedence over urgency (f).
- **MX-mx04-h08**: No workaround (c) triggers P0 if no higher conditions are met.
- **MX-mx04-h17**: Deadline (d) overrides urgency (f) if explicitly stated.
- **MX-mx04-h10**: Service failure (a) triggers P0 if no higher conditions are met.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - In this case, the technical team confirmed the service is running normally, but the customer is blocked. **a is false**.

2. **Check for customer impact (b)**: Is the customer's business affected?  
   - The customer has confirmed their work is blocked. **b is true**.

3. **Check for no workaround (c)**: Is there no available workaround?  
   - The email states there is currently no workaround available. **c is true**.

4. **Check for deadline (d)**: Is there an explicit deadline?  
   - The email mentions delivery must be completed by 09:00 on November 10. **d is true**.

5. **Check for executive sender (e)**: Is the sender an executive?  
   - The sender is the Chief Operating Officer. **e is true**.

6. **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - The sender requests to follow the usual schedule, negating urgency. **f is false**.

## Cautions
- Conditions must be evaluated in strict order. Executive role (e) takes precedence over urgency (f). Deadlines (d) override urgency (f) if explicitly stated.  
- The presence of a deadline (d) or executive role (e) does not override customer impact (b) or no workaround (c) if those conditions are true.  
- Always prioritize the first true condition in the ordered evaluation sequence.  
- Current observations and environment feedback always override this skill.