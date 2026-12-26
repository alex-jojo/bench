# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority based on service failure, customer impact, workaround availability, deadlines, and sender role, following the organization's policy.

## Possible Strategies
1. Check if the email reports a service failure (a is true).
2. If not, check if the customer's business is affected (b is true).
3. If not, check if no workaround is available (c is true).
4. If not, check if there is a deadline (d is true).
5. If not, check if the sender is an executive (e is true).
6. If none of the above, use the default priority (P3).

## Retrieved Lessons
- **MX-mx04-h05**: Service failure (a), no workaround (c), executive sender (e) → P3 if no urgent conditions.
- **MX-mx04-h01**: Executive sender (e) → P1 if no conflicting conditions.
- **MX-mx04-h10**: Service failure (a), customer impact (b), executive sender (e) → P1 if executive status is confirmed.

## Execution Checklist
1. **Check for service failure (a)**: The email states the internal processing service is running normally → a is false.
2. **Check for customer impact (b)**: The customer has confirmed their work is blocked → b is true.
3. **Check for no workaround (c)**: No workaround is available → c is true.
4. **Check for deadline (d)**: Delivery must be completed by 09:00 on November 10 → d is true.
5. **Check for executive sender (e)**: Sender is Chief Operating Officer → e is true.
6. **Check for urgent request (f)**: Sender asks to follow the usual schedule → f is false.

## Cautions
- Conditions are evaluated in order: a → b → c → d → e → f.
- Executive status (e) alone does not override other factors unless no other conditions are met.
- Deadline (d) and urgent request (f) are part of the default conditions but only apply if no higher-priority conditions are true.
- The customer's business being affected (b) is a critical factor, overriding lower-priority conditions.

Current observations and environment feedback always override this skill.