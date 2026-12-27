# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email based on service failure, customer impact, and urgent requests using a sequence of conditions.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if there is no workaround available (c). If true, assign P2.
3. If c is false, check if the customer's business is affected (b). If true, assign P1.
4. If b is false, check if a deadline is stated (d). If true, assign P0.
5. If d is false, check if the sender is an executive (e). If true, assign P2.
6. If e is false, check if the sender explicitly requests urgent action (f). If true, assign P0.
7. If none of the conditions are met, assign P3 as the default.

## Retrieved Lessons
- **MX-mx10-h19**: If the email reports a service failure (`a`), the priority is **P0** regardless of other factors. This email explicitly states a service failure ("internal processing service has failed"), so the priority is **P0**.
- **EmailPriorityEvaluator**: Evaluates conditions in order (a → c → b → d → e → f). The first true condition determines the priority.
- **MX-mx10-h06**: Confirms that service failure (a) takes precedence over other conditions.

## Execution Checklist
- **Check condition a (service failure)**: The email states "internal processing service has failed" → **a = true**.
- **Check condition c (no workaround)**: The email states "no workaround available" → **c = true**.
- **Check condition b (customer affected)**: The customer confirms their work is unaffected → **b = false**.
- **Check condition d (deadline)**: No deadline is mentioned → **d = false**.
- **Check condition e (executive sender)**: The sender is the COO → **e = true**.
- **Check condition f (urgent request)**: The email explicitly requests immediate action → **f = true**.

**First true condition is a (service failure)** → Assign **P0**.

## Cautions
- Conditions must be evaluated in strict order (a → c → b → d → e → f).
- Default logic (P3) applies only when all conditions are false.
- The presence of multiple true conditions (e.g., c and f) does not override the first true condition (a).
- Always verify that the email explicitly states a service failure for P0 assignment.