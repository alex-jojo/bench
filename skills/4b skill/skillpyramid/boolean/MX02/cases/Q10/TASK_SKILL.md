# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service status, customer impact, workaround availability, and explicit urgency.

## Possible Strategies
1. Check for service failure (a) first. If true, prioritize P0.
2. If service failure is false, check if customer's business is affected (b). If true, prioritize P0.
3. If neither a nor b is true, check if no workaround is available (c). If true, prioritize P2.
4. If none of the above conditions are true, use the default (P3).

## Retrieved Lessons
- **MX-mx02-h08**: If a is true (service failure) but b is false (customer not affected), and c is true (no workaround), prioritize P2.
- **MX-mx02-h02**: If the sender explicitly requests urgent action (f), prioritize P0.
- **MX-mx02-h04**: If a deadline (d) is stated, prioritize P0.

## Execution Checklist
1. **Check service failure (a)**: Is the service running normally? (False in this case)
2. **Check customer impact (b)**: Is the customer's business affected? (True in this case)
   - If true, assign **P0**.
3. **Check workaround availability (c)**: Is a workaround available? (False in this case)
4. **Check deadline (d)**: Is a deadline stated? (False in this case)
5. **Check sender role (e)**: Is the sender an executive? (True in this case)
6. **Check urgent request (f)**: Is there an explicit urgent request? (True in this case)
   - If f is true, assign **P0**.

## Cautions
- Conditions must be evaluated in order: a → b → c. The first true condition determines the priority.
- If multiple conditions are true, prioritize the first one in the sequence.
- The default (P3) is used only when none of the conditions a, b, c are true.
- Explicit urgent requests (f) and deadlines (d) may override other conditions if they are the first true condition.