# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email (P0-P3) based on conditions related to service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email against the following conditions in order:  
1. **a (Service Failure)**: The email reports a service failure.  
2. **b (Customer Impact)**: The customer's business is affected.  
3. **c (Workaround)**: No workaround is available.  
4. **d (Deadline)**: A deadline for completing the work is stated.  
5. **e (Executive)**: The sender is an executive.  
6. **f (Urgent Request)**: The sender explicitly asks for urgent or immediate action.  

The first true condition determines the priority. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx02-h08**: When a service failure is reported but the customer is unaffected, the priority defaults to P2 if no other conditions are met.  
- **MX-mx02-h04**: A stated deadline (d) overrides other factors and triggers P0.  
- **MX-mx02-h07**: A deadline (d) is the critical factor for P0.  
- **MX-mx02-h16**: If no conditions are met, the default is P3.  

## Execution Checklist
1. **Check for Service Failure (a)**: Does the email report a service failure?  
   - **Yes**: Assign P0 (highest priority).  
   - **No**: Proceed to next condition.  
2. **Check for Customer Impact (b)**: Is the customer's business affected?  
   - **Yes**: Assign P0.  
   - **No**: Proceed to next condition.  
3. **Check for Workaround (c)**: Is no workaround available?  
   - **Yes**: Assign P2 if no other conditions are met.  
   - **No**: Proceed to next condition.  
4. **Check for Deadline (d)**: Is a deadline stated?  
   - **Yes**: Assign P0.  
   - **No**: Proceed to next condition.  
5. **Check for Executive (e)**: Is the sender an executive?  
   - **Yes**: Assign P0.  
   - **No**: Proceed to next condition.  
6. **Check for Urgent Request (f)**: Does the sender explicitly ask for urgent action?  
   - **Yes**: Assign P0.  
   - **No**: Default to P3.  

## Cautions
- Conditions must be evaluated in strict order.  
- Prioritize urgency (f) over deadlines (d) if both apply.  
- Verify that all facts are correctly mapped to conditions.  
- The default (P3) applies only when none of the conditions are met.  
- Ensure that the email's content is fully analyzed for all six facts (a, b, c, d, e, f).  

Current observations and environment feedback always override this skill.