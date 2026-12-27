# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority based on service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check for no workaround (c). If true, assign P2.
3. If no service failure or workaround, check if customer business is affected (b). If true, assign P1.
4. If no service failure, workaround, or customer impact, check for deadlines (d). If true, assign P0.
5. If no service failure, workaround, customer impact, or deadline, check if sender is executive (e). If true, assign P2.
6. If no service failure, workaround, customer impact, deadline, or executive sender, check for explicit urgency (f). If true, assign P0.
7. Default to P3 if none of the conditions are met.

## Retrieved Lessons
- **MX-mx10-h19**: If service failure (a) is true, priority is P0 regardless of other factors.
- **EmailPriorityEvaluator**: Conditions are evaluated in sequence (a → c → b → d → e → f), with P0 for service failure and P3 as default.
- **MX-mx10-h04**: Delegates to EmailPriorityEvaluator when service failure is reported.
- **MX-mx10-h06**: Evaluates conditions in order, with P0 for service failure and P3 as default.

## Execution Checklist
- **Check condition a (service failure)**: The email states "internal processing service has failed" → **true**.
- **Assign priority P0** as per condition a, overriding other factors (customer unaffected, workaround available, no deadline).
- **Verify** that no subsequent conditions (c, b, d, e, f) are evaluated since a is true.
- **Confirm** that the first true condition (a) dictates the priority.

## Cautions
- Always prioritize **P0** if service failure (a) is explicitly stated.
- Ensure conditions are evaluated in strict order (a → c → b → d → e → f).
- Environment feedback may override the logic if the email's context changes.
- Avoid conflating secondary factors (d, e, f) with primary conditions (a, b, c).