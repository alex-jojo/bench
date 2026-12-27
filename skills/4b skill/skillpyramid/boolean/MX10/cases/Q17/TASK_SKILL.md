# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority of an email based on the presence of service failure, customer impact, deadlines, executive involvement, or urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If none of the above, check if there is a deadline (d). If true, assign P0.
5. If not, check if the sender is an executive (e). If true, assign P2.
6. If not, check if the sender explicitly asks for urgent action (f). If true, assign P0.
7. If none of the conditions are met, assign P3.

## Retrieved Lessons
- **MX-mx10-h19**: If the email reports a service failure (a), the priority is P0 regardless of other factors.
- **EmailPriorityEvaluator**: Evaluates conditions in sequence (a → c → b → d → e → f) and assigns priority based on the first true condition.
- **MX-mx10-h18**: Uses a standardized evaluator for service failure and customer impact scenarios.

## Execution Checklist
- **Check condition a (service failure)**: The email states the service is running normally → a is false.
- **Check condition c (no workaround)**: A workaround is available → c is false.
- **Check condition b (customer affected)**: The customer's work is unaffected → b is false.
- **Check condition d (deadline)**: A deadline of 09:00 on November 10 is stated → d is true.
- **Check condition e (executive sender)**: The sender is an executive → e is true.
- **Check condition f (urgent request)**: The sender requests to follow the usual schedule → f is false.
- **Assign priority**: The first true condition is d (deadline), so priority is P0.

## Cautions
- Conditions must be evaluated in strict order (a → c → b → d → e → f).
- Default logic (P3) applies only when all conditions are false.
- If a deadline (d) is true, it overrides other conditions and sets priority to P0.
- Ensure the deadline is explicitly stated in the email body.
- Verify that the sender's role (e) and urgent request (f) are correctly assessed.