# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To determine the priority of an email based on a structured hierarchy of conditions, including service failure, business impact, deadlines, executive involvement, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Else, check if the customer's business is affected (b). If true, assign P1.
3. Else, check if no workaround is available (c). If true, assign P2.
4. Else, check if a deadline is stated (d). If true, assign P1.
5. Else, check if the sender is an executive (e). If true, assign P1.
6. Else, check if the sender explicitly asks for urgent action (f). If true, assign P0.
7. Default: Assign P3 if none of the above conditions are met.

## Retrieved Lessons
- **hierarchical-priority-assessment**: Evaluates email priority by checking conditions in order (a-f) and applying the first true condition.
- **MX-mx05-h07**: Uses a hierarchical approach to evaluate conditions and delegate to a shared priority assessment skill.
- **MX-mx05-h06**: Ensures "no workaround available" (c) takes precedence over other conditions.

## Execution Checklist
- **Check condition a (service failure)**: The email states the internal processing service is running normally → false.
- **Check condition b (customer's business affected)**: The customer confirms their work is unaffected → false.
- **Check condition c (no workaround available)**: A workaround is available → false.
- **Check condition d (deadline)**: No agreed delivery date → false.
- **Check condition e (executive sender)**: Sender is Chief Operating Officer → true → assign P1.
- **Check condition f (urgent request)**: "This is urgent. Please act immediately..." → true, but e is already true → P1 remains.

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.
- Always verify that the first true condition in the hierarchy is applied.
- The default (P3) applies only if none of the conditions are met.