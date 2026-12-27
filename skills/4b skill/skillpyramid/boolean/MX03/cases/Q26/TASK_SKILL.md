# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on conditions related to service failures, business impact, workarounds, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, prioritize P0/P1/P2 based on additional factors.
2. If a is false, check if the customer's business is affected (b) and no workaround is available (c). If (b AND c) is true, prioritize P0/P1/P2.
3. If neither a nor (b AND c) is true, check for a deadline (d). If true, prioritize P0.
4. If none of the above conditions are met, default to P3.

## Retrieved Lessons
- **MX-mx03-h14**: If no workaround is available (c), prioritize P2.
- **MX-mx03-h19**: If an executive sender (e) includes a deadline (d), prioritize P0.
- **MX-mx03-h04**: If no conditions (a, b, c, d) are met, default to P3.

## Execution Checklist
1. **Check for service failure (a)**: The email states the internal processing service is running normally → **False**.
2. **Check for customer impact (b) and no workaround (c)**: The customer's work is unaffected, and a workaround is available → **False**.
3. **Check for deadline (d)**: No agreed deadline is mentioned → **False**.
4. **Check for urgent request (f)**: The sender explicitly asks for immediate action → **True**.
5. **Default to P3**: Since none of the conditions (a, b, c, d) are true, use the default priority.

## Cautions
- Ensure conditions are evaluated in order (a, b, c, d).
- Urgent requests (f) are not part of the primary conditions but may influence the final decision if the default is P3.
- The email's urgency (f) does not override the default priority unless explicitly stated in the conditions.