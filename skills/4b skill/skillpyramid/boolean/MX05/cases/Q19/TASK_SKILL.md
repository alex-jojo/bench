# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on sender role, urgency, customer impact, and service status, following organizational policy conditions.

## Possible Strategies
1. Check for service failure (a) → P0
2. Check for customer impact (b) → P1
3. Check for no workaround (c) → P2
4. If none of the above, evaluate the default (d, e, f). The default is determined by the presence of deadline (d), executive sender (e), or urgent request (f). If any of these are true, assign priority based on their precedence.

## Retrieved Lessons
- **MX-mx05-h19**: Deadline (d) is the first condition to check. If true, assign P3.
- **MX-mx05-h06**: No workaround (c) is a critical factor. If true, assign P2.
- **MX-mx05-h09**: Urgent request (f) overrides service failure (a) if no deadline (d) is set. Assign P1.
- **MX-mx05-h12**: Service failure (a) and customer impact (b) trigger P0 if confirmed.

## Execution Checklist
1. **Service Failure (a)**: Is the email reporting a service failure? (False in this case)
2. **Customer Impact (b)**: Is the customer's business affected? (False in this case)
3. **No Workaround (c)**: Is a workaround unavailable? (False in this case)
4. **Deadline (d)**: Is there a stated deadline? (False in this case)
5. **Executive Sender (e)**: Is the sender an executive? (True in this case)
6. **Urgent Request (f)**: Does the sender explicitly ask for urgent action? (True in this case)

## Cautions
- Conditions are evaluated in strict order (a → b → c → default).
- The default (d, e, f) is not a single priority but a combination of factors. If any of d, e, or f are true, the priority is determined by their precedence.
- If the sender is an executive (e) and explicitly requests urgent action (f), the priority is P0 unless overridden by a deadline (d) or customer impact (b).
- Always verify the email content against the conditions before applying the priority.