# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on specific conditions related to service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email's content against the following conditions in order:  
1. **Service failure (a)**: If the email reports a service failure, assign P0.  
2. **Customer impact (b)**: If the customer's business is affected, assign P0.  
3. **No workaround (c)**: If no workaround is available, assign P2.  
4. **Deadline (d)**: If a deadline is stated, assign P0.  
5. **Sender is executive (e)**: If the sender is an executive, assign P0.  
6. **Urgent request (f)**: If the sender explicitly asks for urgent action, assign P0.  
7. **Default**: If none of the above apply, assign P3.

## Retrieved Lessons
- **MX-mx02-h20**: Urgent requests (f) override other factors if explicitly stated.  
- **MX-mx02-h08**: Service failures (a) do not independently elevate priority if the customer is unaffected (b is false).  
- **MX-mx02-h10**: Deadlines (d) or urgent requests (f) trigger P0 if no higher-priority conditions are met.  

## Execution Checklist
1. **Check for service failure (a)**: Does the email report a service failure?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  
2. **Check for customer impact (b)**: Is the customer's business affected?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  
3. **Check for no workaround (c)**: Is there no workaround available?  
   - Yes → Assign **P2**.  
   - No → Proceed to next condition.  
4. **Check for deadline (d)**: Is a deadline explicitly stated?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  
5. **Check for sender role (e)**: Is the sender an executive?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  
6. **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - Yes → Assign **P0**.  
   - No → Assign **P3**.  

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- Urgent requests (f) only override other factors if no higher-priority conditions (a, b, c, d, e) are met.  
- The default (P3) applies only when none of the conditions are true.  
- Always prioritize the first true condition in the sequence.  
- Current observations and environment feedback always override this skill.