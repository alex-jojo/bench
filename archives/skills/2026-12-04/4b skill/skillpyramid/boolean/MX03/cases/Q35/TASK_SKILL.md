# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email as P0, P1, P2, or P3 based on the sender's role, service failure, customer impact, workaround availability, deadlines, and urgent requests.

## Possible Strategies
1. Check for service failure (a). If true, assign P0.
2. If no service failure, check if the customer's business is affected (b). If true, assign P1.
3. If neither a nor b is true, check if no workaround is available (c). If true, assign P1.
4. If none of the above, check for a deadline (d), executive sender (e), or urgent request (f). If any are true, assign P0.
5. If none of the conditions are true, assign P3.

## Retrieved Lessons
- **MX-mx03-h16**: Service failure (a) directly triggers P0, overriding other factors like customer impact or executive involvement.
- **MX-mx03-h20**: Service failure (a) and urgent request (f) together confirm P0 when a workaround is available and the customer is unaffected.
- **MX-mx03-h09**: Service failure (a) with executive sender (e) and no workaround (c) leads to P2 if the customer is unaffected.

## Execution Checklist
1. **Check for service failure (a)**: The email states the internal processing service has failed.  
   - **a = true** → Assign **P0**.  
2. **If a is false**, check if the customer's business is affected (b):  
   - The email says the customer's work is blocked.  
   - **b = true** → Assign **P1**.  
3. **If a and b are false**, check if no workaround is available (c):  
   - The email states a workaround is available.  
   - **c = false** → Skip to next condition.  
4. **If a, b, c are false**, check for a deadline (d), executive sender (e), or urgent request (f):  
   - Deadline: "Delivery must be completed by 09:00 on November 10" → **d = true**.  
   - Executive sender: "Chief Operating Officer" → **e = true**.  
   - Urgent request: "This is urgent. Please act immediately" → **f = true**.  
   - At least one of d, e, or f is true → Assign **P0**.  
5. **If all conditions are false**, assign **P3**.

## Cautions
- Conditions are evaluated in strict order. Service failure (a) takes precedence over other factors.
- Executive sender (e) and urgent request (f) only apply if earlier conditions (a, b, c) are false.
- Always verify the email's content against the conditions before applying the priority.