# Hierarchical Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically determine the priority of an email by evaluating a predefined hierarchy of conditions.

## Possible Strategies
1. Check if condition a (service failure) is true → if yes, assign P0.
2. Else check condition b (customer's business affected) → if yes, assign P1.
3. Else check condition c (no workaround available) → if yes, assign P2.
4. Else check condition d (deadline) → if yes, assign P1.
5. Else check condition e (executive sender) → if yes, assign P1.
6. Else check condition f (urgent request) → if yes, assign P0.
7. Default: Assign P3 if none of the above conditions are met.

## Retrieved Lessons
- **MX-mx05-h08**: Delegates priority determination to the hierarchical-priority-assessment skill when an email reports a service failure and the customer's business is affected.
- **hierarchical-priority-assessment**: Evaluates email priority based on a hierarchical assessment of six conditions (a-f) and a default priority.
- **MX-mx05-h07**: Uses a hierarchical assessment of service failure, business impact, workaround availability, deadlines, executive involvement, and urgent requests.
- **MX-mx05-h02**: Applies a hierarchical assessment of service failure, business impact, workaround availability, deadlines, executive involvement, and urgent requests.

## Execution Checklist
- **Check condition a (service failure)**: The email states the service is running normally → **False**.
- **Check condition b (customer's business affected)**: The customer's work is blocked → **True** → Assign **P1**.
- **Check condition c (no workaround available)**: A workaround is available → **False**.
- **Check condition d (deadline)**: No agreed deadline → **False**.
- **Check condition e (executive sender)**: Sender is a Project Specialist → **False**.
- **Check condition f (urgent request)**: "This is urgent. Please act immediately" → **True**, but condition b is already true → **P1** is the final priority.

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).
- The default (P3) applies only if none of the conditions are met.
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.
- Current observations and environment feedback always override this skill.