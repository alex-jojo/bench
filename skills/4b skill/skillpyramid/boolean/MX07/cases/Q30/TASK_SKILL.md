# Email Priority Determination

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
7. If none of the above apply, default to P3.

## Retrieved Lessons
- **priority-determination**: Evaluate conditions in strict sequence (a → b → c → d → e → f). Service failure (a) takes precedence over other conditions.
- **MX-mx07-h08**: Deadlines (d) and executive status (e) have priority over customer impact (b) when earlier conditions are false.
- **MX-mx07-h04**: No workaround (c) takes precedence over customer impact (b).

## Execution Checklist
1. **Check a (Service Failure)**: The email reports a service failure (technical team confirmed internal processing service has failed). **True** → Assign P0.
2. **Check b (Customer Impact)**: Customer's work is blocked. **True** → But a is already true, so this step is skipped.
3. **Check c (No Workaround)**: No workaround available. **True** → But a is already true, so this step is skipped.
4. **Check d (Deadline)**: Deadline of 09:00 on November 10 is stated. **True** → But a is already true, so this step is skipped.
5. **Check e (Executive)**: Sender is a COO (executive). **True** → But a is already true, so this step is skipped.
6. **Check f (Urgent Request)**: "This is urgent. Please act immediately..." **True** → But a is already true, so this step is skipped.
7. **Default to P3**: Not applicable since a is true.

## Cautions
- Conditions must be evaluated in strict sequence. If a (service failure) is true, subsequent conditions (b, c, d, e, f) are irrelevant.
- Executive status (e) and urgent request (f) only apply if earlier conditions (a, b, c, d) are false.
- The deadline (d) is only checked if a, b, c are false. In this case, a is true, so d is not evaluated.
- The priority is determined by the first true condition in the sequence. If a is true, the priority is P0 regardless of other factors.