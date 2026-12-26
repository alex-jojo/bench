# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To classify the priority of an email (P0-P3) based on a hierarchical evaluation of six conditions: service failure, business impact, no workaround, deadline, executive sender, and urgent request.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Else, check if the customer's business is affected (b). If true, assign P1.
3. Else, check if no workaround is available (c). If true, assign P2.
4. Else, check if a deadline is stated (d). If true, assign P1.
5. Else, check if the sender is an executive (e). If true, assign P1.
6. Else, check if urgent action is explicitly requested (f). If true, assign P0.
7. Default to P3 if none of the conditions are met.

## Retrieved Lessons
- **Hierarchical-priority-assessment**: Evaluates conditions in strict order (a → b → c → d → e → f).
- **MX-mx05-h06**: Enforces P2 when "no workaround available" (c) is explicitly stated.
- **MX-mx05-h07**: Validates that deadlines (d) and executive involvement (e) are evaluated after service failure (a).

## Execution Checklist
1. **Check condition a (service failure)**: The email states "internal processing service has failed" → **True**. Assign **P0**.
2. **Verify condition c (no workaround available)**: The email mentions "no workaround available" → **True**, but condition a takes precedence.
3. **Check condition d (deadline)**: The email specifies "delivery must be completed by 09:00 on November 10" → **True**, but condition a overrides.
4. **Check condition e (executive sender)**: Sender is "Chief Operating Officer" → **True**, but condition a takes precedence.
5. **Check condition f (urgent request)**: The email says "Please follow up on the usual schedule" → **False** (no explicit urgent request).

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f). 
- "No workaround available" (c) only overrides other conditions if a, b, or d are false.
- Executive involvement (e) and deadlines (d) do not override condition a (service failure).
- The default (P3) applies only if none of the conditions are met.