# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six facts: service failure, customer impact, workaround availability, deadline, sender role, and urgent request.

## Possible Strategies
Evaluate the email against six facts in order of priority: a (service failure), b (customer impact), c (workaround availability), d (deadline), e (sender is executive), f (urgent request). The first true condition determines the priority. If none are true, use the default (P3).

## Retrieved Lessons
- **MX-mx07-h05**: If the customer's business is affected (b), assign P1.
- **MX-mx07-h04**: If no workaround is available (c), assign P2.
- **MX-mx07-h08**: If a deadline (d) or executive sender (e) is present, prioritize accordingly.
- **MX-mx07-h20**: A service failure (a) overrides all other factors, assigning P0.

## Execution Checklist
1. **Check a (Service Failure)**: Is the email reporting a service failure?  
   - If true → **P0** (highest priority).  
   - If false → Proceed to next condition.  

2. **Check b (Customer Impact)**: Is the customer's business affected?  
   - If true → **P1**.  
   - If false → Proceed to next condition.  

3. **Check c (Workaround Availability)**: Is no workaround available?  
   - If true → **P2**.  
   - If false → Proceed to next condition.  

4. **Check d (Deadline)**: Is a deadline stated?  
   - If true → **P0** (overrides other conditions).  
   - If false → Proceed to next condition.  

5. **Check e (Executive Sender)**: Is the sender an executive?  
   - If true → **P0** (overrides other conditions).  
   - If false → Proceed to next condition.  

6. **Check f (Urgent Request)**: Does the sender explicitly ask for urgent action?  
   - If true → **P0** (overrides other conditions).  
   - If false → Default to **P3**.  

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).  
- Deadlines (d) and executive status (e) take precedence over other conditions if true.  
- If multiple conditions are true, the first in the ordered list determines the priority.  
- The email's content (e.g., "Please follow up on the usual schedule") negates urgent requests (f).  
- Always prioritize the first true condition in the ordered list.  
- Current observations and environment feedback always override this skill.