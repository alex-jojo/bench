# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically determine the priority of an email by evaluating a predefined hierarchy of conditions (a-f) and a default priority (P3).

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Else, check if the customer's business is affected (b). If true, assign P1.
3. Else, check if no workaround is available (c). If true, assign P2.
4. Else, check if a deadline is stated (d). If true, assign P1.
5. Else, check if the sender is an executive (e). If true, assign P1.
6. Else, check if the sender explicitly asks for urgent or immediate action (f). If true, assign P0.
7. Default: Assign P3 if none of the conditions are met.

## Retrieved Lessons
- **Hierarchical-priority-assessment**: Evaluates conditions in order (a-f) and assigns priority based on the first true condition.
- **MX-mx05-h06**: Ensures "no workaround available" (c) takes precedence over other conditions when explicitly stated.
- **MX-mx05-h08**: Delegates to hierarchical-priority-assessment when service failure (a) and business impact (b) are both true.

## Execution Checklist
- **Check condition a**: Does the email report a service failure? (Yes/No)
- **Check condition b**: Is the customer's business affected? (Yes/No)
- **Check condition c**: Is no workaround available? (Yes/No)
- **Check condition d**: Is a deadline stated? (Yes/No)
- **Check condition e**: Is the sender an executive? (Yes/No)
- **Check condition f**: Does the sender explicitly ask for urgent action? (Yes/No)
- **Assign priority**: Apply the first true condition or default to P3.

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).
- "No workaround available" (c) overrides other conditions when explicitly true.
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.
- Current observations and environment feedback always override this skill.