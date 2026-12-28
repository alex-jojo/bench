# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If c is false, check if a deadline is stated (d). If true, assign P0.
5. If d is false, check if the sender is an executive (e). If true, assign P2.
6. If e is false, check if an urgent request is explicitly made (f). If true, assign P0.
7. If none of the above apply, assign P3.

## Retrieved Lessons
- **priority-determination**: Conditions must be evaluated in strict sequence (a → b → c → d → e → f). Service failure (a) takes precedence over other conditions.
- **MX-mx07-h06**: Deadlines (d) and executive status (e) have priority over customer impact (b), but only if earlier conditions (a, c) are false.
- **MX-mx07-h05**: No workaround (c) takes precedence over customer impact (b), but only if earlier conditions (a, d, e, f) are false.
- **MX-mx07-h08**: Urgent requests (f) override all conditions except service failure (a).

## Execution Checklist
- **Check a**: Does the email report a service failure? (True in this case: "internal processing service has failed")
- **Check b**: Is the customer's business affected? (True: "customer has confirmed that their work is blocked")
- **Check c**: Is no workaround available? (True: "There is currently no workaround available for this request")
- **Check d**: Is a deadline stated? (True: "delivery must be completed by 09:00 on November 10")
- **Check e**: Is the sender an executive? (False: "Project Specialist")
- **Check f**: Is there an explicit urgent request? (False: "Please follow up on the usual schedule")

## Cautions
- Condition order is critical: a → b → c → d → e → f. Deadlines (d) and executive status (e) only override later conditions if earlier ones (a, c) are false.
- "Follow the usual schedule" negates urgent request (f), even if a deadline is near.
- Default to P3 only if all conditions fail. Always verify the sender's role and urgency explicitly.