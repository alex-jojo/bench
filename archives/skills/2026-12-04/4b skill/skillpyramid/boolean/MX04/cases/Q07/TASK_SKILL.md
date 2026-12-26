# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority based on service failure, workaround availability, and sender role, with defaults applied when no urgent conditions are met.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If no service failure, check if no workaround is available (c). If true, assign P2.
3. If no workaround, check if the sender is an executive (e). If true, assign P1.
4. If none of the above, default to P3.

## Retrieved Lessons
- **MX-mx04-h06**: No workaround (c) maps to P2.
- **MX-mx04-h01**: Executive sender (e) maps to P1.
- **MX-mx04-h05**: Service failure (a) with no workaround (c) and executive sender (e) leads to P3, but this case does not apply here.

## Execution Checklist
- **Check for service failure (a)**: Is the email reporting a service failure?  
  - If true → Assign **P0**.
- **Check for no workaround (c)**: Is there no available workaround?  
  - If true → Assign **P2**.
- **Check for executive sender (e)**: Is the sender an executive?  
  - If true → Assign **P1**.
- **Default**: If none of the above conditions are met → Assign **P3**.

## Cautions
- Conditions are evaluated in strict order: a → c → e → default.
- Executive status (e) overrides other conditions only when explicitly true.
- Ensure all conditions are checked in sequence; skipping steps may lead to incorrect prioritization.
- The default (P3) applies only when no urgent factors (a, c, e) are present.
- The sender's role (e) is critical for overriding other conditions.