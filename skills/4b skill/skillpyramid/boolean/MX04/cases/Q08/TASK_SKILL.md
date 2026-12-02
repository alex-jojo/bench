# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, executive sender status, and explicit urgency requests.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check if customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If c is false, check for deadline (d). If true, assign P0.
5. If d is false, check if sender is executive (e). If true, assign P1.
6. If e is false, check for urgent request (f). If true, assign P0.
7. If none of the above conditions are true, default to P3.

## Retrieved Lessons
- **MX-mx04-h05**: Service failure (a) with no workaround (c) and executive sender (e) may default to P3 if no urgent conditions apply.
- **MX-mx04-h06**: Customer business impact (b) directly maps to P1.
- **MX-mx04-h01**: Executive sender (e) overrides other conditions when true.
- **MX-mx04-h04**: Deadline (d) and urgent request (f) escalate priority to P0 when no executive status is present.

## Execution Checklist
1. **Check service failure (a)**: "Internal processing service is running normally" → false.
2. **Check customer business impact (b)**: "Customer has confirmed their work is blocked" → true → assign **P1**.
3. **No need to check remaining conditions** since b is true.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Executive sender status (e) only overrides when no other urgent conditions are present.
- Default to P3 only when all conditions (a-f) are false.
- The email explicitly asks to follow the usual schedule (f is false), which does not negate urgency from other conditions.