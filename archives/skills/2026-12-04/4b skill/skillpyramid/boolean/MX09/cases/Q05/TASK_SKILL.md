# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, prioritize based on a.
2. If a is false, check if the customer's business is affected (b). If true, prioritize based on b.
3. If b is false, check if no workaround is available (c). If true, prioritize based on c.
4. If none of a, b, c are true, evaluate the default conditions (d, e, f).

## Retrieved Lessons
- **Service Failure (a)**: If true, priority is P0 if the customer is affected (b is true). If the customer is unaffected (b is false), priority is P2.
- **No Workaround (c)**: If true, priority is P2.
- **Executive Sender (e)**: If true and no higher-priority conditions are met, priority may be P2.
- **Deadline (d)**: If true and no higher-priority conditions are met, priority may be P1.
- **Urgent Request (f)**: If true and no higher-priority conditions are met, priority may be P0.

## Execution Checklist
1. **Check for Service Failure (a)**: 
   - The email reports a service failure. 
   - If true, check if the customer is affected (b). 
   - If the customer is affected (b is true), assign P0.
   - If the customer is unaffected (b is false), assign P2.
2. **Check for Customer Impact (b)**: 
   - The customer's business is affected. 
   - If true, assign P0.
3. **Check for No Workaround (c)**: 
   - The email states no workaround is available. 
   - If true, assign P2.
4. **Check for Deadline (d)**: 
   - The email states a deadline. 
   - If true and no higher-priority conditions are met, assign P1.
5. **Check for Executive Sender (e)**: 
   - The sender is an executive. 
   - If true and no higher-priority conditions are met, assign P2.
6. **Check for Urgent Request (f)**: 
   - The sender explicitly asks for urgent or immediate action. 
   - If true and no higher-priority conditions are met, assign P0.

## Cautions
- Conditions are evaluated strictly in order. 
- Executive sender role (e) only applies if no higher-priority conditions are met. 
- Deadline (d) is only considered if a, b, c are false. 
- The priority mapping for a is not fixed and depends on the customer's impact (b). 
- Always verify the email content against the conditions and adjust based on the provided examples and feedback.