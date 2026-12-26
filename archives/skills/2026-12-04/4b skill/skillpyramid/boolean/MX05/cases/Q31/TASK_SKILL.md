# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically determine the priority of an email by evaluating a predefined hierarchy of conditions (a-f) and a default priority level (P3).

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Else, check if the customer's business is affected (b). If true, assign P1.
3. Else, check if no workaround is available (c). If true, assign P2.
4. Else, check if a deadline is stated (d). If true, assign P1.
5. Else, check if the sender is an executive (e). If true, assign P1.
6. Else, check if the sender explicitly asks for urgent action (f). If true, assign P0.
7. Default: Assign P3 if none of the conditions are met.

## Retrieved Lessons
- **Hierarchical-priority-assessment**: Ensures conditions are evaluated in strict order (a → b → c → d → e → f).
- **MX-mx05-h07**: Emphasizes the hierarchy of conditions and overrides based on explicit statements.
- **MX-mx05-h06**: Highlights precedence of "no workaround available" (c) over other conditions.

## Execution Checklist
- **Check condition a (service failure)**: The email states the service is running normally → false.
- **Check condition b (customer's business affected)**: The customer's work is blocked → true. Assign **P1**.
- **Check condition c (no workaround available)**: A workaround is available → false.
- **Check condition d (deadline)**: Delivery must be completed by 09:00 on November 10 → true, but condition b is already true → no action.
- **Check condition e (executive)**: Sender is a Project Specialist → false.
- **Check condition f (urgent request)**: Sender requests to follow the usual schedule → false.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- The default (P3) applies only if none of the conditions are met.
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.
- Current observations and environment feedback always override this skill.