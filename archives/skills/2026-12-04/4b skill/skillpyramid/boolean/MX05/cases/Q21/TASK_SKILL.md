# Hierarchical Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically determine the priority of an email by evaluating a predefined hierarchy of conditions. The first true condition (a-f) determines the priority; if none are true, the default (P3) is applied.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Else, check if the customer's business is affected (b). If true, assign P1.
3. Else, check if no workaround is available (c). If true, assign P2.
4. Else, check if a deadline is stated (d). If true, assign P1.
5. Else, check if the sender is an executive (e). If true, assign P1.
6. Else, check if an urgent request is explicitly made (f). If true, assign P0.
7. Default: Assign P3 if none of the conditions are met.

## Retrieved Lessons
- **Hierarchical-priority-assessment**: Evaluates conditions in order (a → b → c → d → e → f), ensuring the first true condition determines the priority.
- **MX-mx05-h07**: Uses service failure, business impact, and deadlines to prioritize emails.
- **MX-mx05-h06**: Focuses on workaround availability, ensuring P2 is applied if "no workaround available" is explicitly stated.
- **MX-mx05-h02**: Assesses executive involvement and urgent requests to adjust priority.

## Execution Checklist
- **Check condition a**: Does the email report a service failure? (False: "internal processing service is running normally")
- **Check condition b**: Is the customer's business affected? (True: "customer has confirmed their work is blocked")
- **Check condition c**: Is no workaround available? (False: "workaround is available")
- **Check condition d**: Is a deadline stated? (False: "no agreed delivery date or completion deadline")
- **Check condition e**: Is the sender an executive? (True: "Chief Operating Officer")
- **Check condition f**: Is there an urgent request? (False: "Please follow up on the usual schedule")

## Cautions
- Conditions must be evaluated in order (a → b → c → d → e → f). Once a condition is met, subsequent checks are skipped.
- The default (P3) applies only if none of the conditions are true.
- Executive involvement (e) and urgent requests (f) do not override higher-priority conditions (e.g., condition b) if they are already met.
- Misinterpretation of email content (e.g., deadlines, workaround availability) can lead to incorrect priority assignments.

Current observations and environment feedback always override this skill.