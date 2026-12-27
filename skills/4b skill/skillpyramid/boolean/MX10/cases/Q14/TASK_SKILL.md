# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority of an email based on service failure, customer impact, and urgent requests.

## Possible Strategies
Evaluate conditions in sequence (a, b, c) and assign priority based on the first true condition. If none apply, use the default (d, e, f).

## Retrieved Lessons
- **MX-mx10-h18**: Service failure evaluation (P0 if a is true).
- **EmailPriorityEvaluator**: Sequential condition checking (a → c → b → d → e → f).
- **MX-mx10-h06**: Service failure and customer impact handling (P0 if a is true).

## Execution Checklist
1. **Check for service failure (a)**: The email reports a service failure if the internal processing service is described as failing. In this case, the service is running normally, so **a = false**.
2. **Check for customer business impact (b)**: The customer's work is blocked, so **b = true**.
3. **Check for no workaround (c)**: The email states there is no workaround, so **c = true**.
4. **Check for deadlines (d)**: No deadline is mentioned, so **d = false**.
5. **Check for executive sender (e)**: The sender is a Project Specialist, so **e = false**.
6. **Check for urgent request (f)**: The sender explicitly asks for immediate action, so **f = true**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Default (P3) applies only when a, b, c, d, e, f are all false.
- Ensure the first true condition in the sequence determines the priority.
- If a is true, assign P0 regardless of other conditions.
- If c is true, assign P2.
- If b is true, assign P1.
- If f is true, assign P0.

Current observations and environment feedback always override this skill.