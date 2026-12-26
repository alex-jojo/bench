# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To determine the priority of an email by evaluating a predefined hierarchy of conditions related to service failures, business impact, deadlines, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If none of the above, check if a deadline is stated (d). If true, assign P1.
5. If not, check if the sender is an executive (e). If true, assign P1.
6. If not, check if an urgent request is made (f). If true, assign P0.
7. Default to P3 if none of the conditions are met.

## Retrieved Lessons
- **hierarchical-priority-assessment**: Evaluates conditions in strict order (a → b → c → d → e → f) with P0 for service failures and P1 for deadlines/urgent requests.
- **MX-mx05-h08**: Delegates to a standardized framework when service failure and business impact are present.
- **MX-mx05-h07**: Uses a structured hierarchy to prioritize emails with service failures, deadlines, and urgent requests.

## Execution Checklist
1. **Check condition a (service failure)**: The email states "internal processing service has failed" → **True**.
2. **Assign priority P0** (service failure takes precedence over other conditions).
3. **Verify**: The email explicitly reports a service failure (a), so P0 is the correct priority.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Deadlines (d) and urgent requests (f) only override lower-priority conditions if not covered by a, b, or c.
- The default (P3) applies only if none of the conditions are met.
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.

Current observations and environment feedback always override this skill.