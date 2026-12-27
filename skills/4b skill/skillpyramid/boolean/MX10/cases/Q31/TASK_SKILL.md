# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority of an email based on a sequence of conditions related to service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Possible Strategies
Evaluate the email against the standardized priority conditions in sequence (a → c → b → d → e → f). Assign priority based on the first true condition or default (P3).

## Retrieved Lessons
- **EmailPriorityEvaluator**: Evaluates conditions in order (a → c → b → d → e → f) and assigns priority based on the first true condition.
- **MX-mx10-h19**: Prioritizes P0 if service failure (a) is explicitly stated.
- **MX-mx10-h06**: Delegates to EmailPriorityEvaluator for service failure and customer impact scenarios.

## Execution Checklist
1. **Check condition a (service failure)**: The email states the internal processing service is running normally → **false**.
2. **Check condition c (no workaround)**: A workaround is available → **false**.
3. **Check condition b (customer affected)**: Customer's work is blocked → **true**. Assign **P1**.
4. **Check condition d (deadline)**: Deadline of 09:00 on November 10 is mentioned, but condition b is true → **not checked**.
5. **Check condition e (executive sender)**: Sender is a Project Specialist → **false**.
6. **Check condition f (urgent request)**: Sender asks to follow usual schedule → **false**.

## Cautions
- Always prioritize **P0** if condition a is true, even if other conditions suggest lower priority.
- Ensure conditions are evaluated in the specified order (a → c → b → d → e → f).
- The deadline (d) is not part of the three conditions (a, b, c) in this case, so it is not considered.
- Current observations and environment feedback always override this skill.