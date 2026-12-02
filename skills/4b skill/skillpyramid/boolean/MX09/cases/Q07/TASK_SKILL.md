# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six conditions: service failure, customer impact, workaround availability, deadline, sender role, and urgent request. The first true condition determines the priority; if none are true, the default is P3.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) sequentially. The first true condition dictates the priority.
2. **Default to P3**: If none of the conditions are true, assign P3.
3. **Prioritize Workarounds**: If no workaround is available (c), prioritize P2. If a service failure is reported (a), prioritize P0. Urgent requests (f) or deadlines (d) may influence the default but do not override primary conditions.

## Retrieved Lessons
- **MX-mx09-h10**: No workaround (c) → P2. This overrides other conditions (d, e, f) if c is true.
- **MX-mx09-h11**: Default to P3 if all conditions a, b, c are false, even if deadlines (d) or executive requests (e/f) are present.
- **MX-mx09-h14**: Service failure (a) → P0. Customer impact (b) is secondary but does not override a.
- **MX-mx09-h17**: Urgent request (f) may trigger P0/P1, but only if a, b, c are false. Otherwise, default to P2.

## Execution Checklist
1. **Check Condition a (Service Failure)**: Does the email report a service failure? If true → P0.
2. **Check Condition b (Customer Impact)**: Is the customer's business affected? If true → P1 (if a is false).
3. **Check Condition c (No Workaround)**: Is no workaround available? If true → P2.
4. **Check Condition d (Deadline)**: Is a deadline stated? If true → P1 (if a, b, c are false).
5. **Check Condition e (Executive)**: Is the sender an executive? If true → P1 (if a, b, c are false).
6. **Check Condition f (Urgent Request)**: Does the sender explicitly ask for urgent action? If true → P0 (if a, b, c are false).
7. **Default to P3**: If none of the above conditions are true, assign P3.

## Cautions
- **Order Matters**: Conditions are evaluated in strict sequence (a → b → c → d → e → f). Earlier conditions override later ones.
- **Default Logic**: P3 applies only when a, b, c are all false. Executive status (e) and deadlines (d) influence the default but not the primary conditions.
- **Urgent Requests (f)**: A request for a non-urgent schedule (e.g., "follow usual schedule") negates urgency, even if a deadline is present.
- **No Workaround (c)**: This is a critical condition that directly triggers P2, overriding other factors like deadlines or executive status.
- **Ambiguity in Conditions**: If multiple conditions are true, the first one in the sequence takes precedence. For example, a service failure (a) always overrides deadlines (d) or executive requests (e/f).