# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the urgency of an email based on six conditions: service failure, customer impact, no workaround, deadline, sender role, and explicit urgency. Assign a priority (P0-P3) according to the first true condition in order.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If c is false, check if a deadline is stated (d). If true, assign P1.
5. If d is false, check if the sender is an executive (e). If true, assign P1.
6. If e is false, check if the sender explicitly asks for urgent action (f). If true, assign P1.
7. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx09-h14**: Service failure (a) directly triggers P0.
- **MX-mx09-h10**: No workaround (c) triggers P2 if a, b are false.
- **MX-mx09-h17**: Deadline (d) and urgency (f) in default cases may trigger P2 if a, b, c are false.
- **MX-mx09-h11**: Executive request (e) for non-urgent schedule (f) overrides urgency, defaulting to P3.
- **MX-mx09-h09**: Service failure (a) and customer unaffected (b) trigger P3 if no deadline or workaround.

## Execution Checklist
1. **Check for service failure (a)**: Does the email report a service failure?  
   - Yes → Assign **P0**.  
   - No → Proceed to next condition.  
2. **Check for customer impact (b)**: Is the customer's business affected?  
   - Yes → Assign **P1**.  
   - No → Proceed to next condition.  
3. **Check for no workaround (c)**: Is there no workaround available?  
   - Yes → Assign **P2**.  
   - No → Proceed to next condition.  
4. **Check for deadline (d)**: Does the email state a deadline?  
   - Yes → Assign **P1**.  
   - No → Proceed to next condition.  
5. **Check for executive sender (e)**: Is the sender an executive?  
   - Yes → Assign **P1**.  
   - No → Proceed to next condition.  
6. **Check for explicit urgency (f)**: Does the sender ask for urgent action?  
   - Yes → Assign **P1**.  
   - No → Default to **P3**.

## Cautions
- Conditions are evaluated in strict order. Ensure all facts are applied correctly without overriding the sequence.  
- If multiple conditions are true, the first true condition in the order (a-f) determines the priority.  
- The presence of a deadline (d) or executive (e) does not override a service failure (a) or customer impact (b).  
- The default (P3) applies only when none of the conditions (a-f) are true.  
- Current observations and environment feedback always override this skill.