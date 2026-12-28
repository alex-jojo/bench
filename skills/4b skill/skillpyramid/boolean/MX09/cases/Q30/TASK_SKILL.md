# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition.

## Possible Strategies
1. **Check service failure (a):** If the email reports a service failure, assign P0.
2. **Else check deadline (d):** If a deadline is stated, assign P0.
3. **Else check no workaround (c):** If no workaround is available, assign P2.
4. **Else check customer impact (b):** If the customer's business is affected, assign P1.
5. **Else check executive sender (e) or urgent request (f):** If the sender is an executive or an urgent request is made, assign P0 or P3.
6. **Default:** If none of the above apply, assign P3.

## Retrieved Lessons
- **email-priority-determination**: Condition logic and priority mapping.
- **MX-mx09-h06**: Deadline evaluation and condition order.
- **MX-mx09-h07**: No workaround and customer impact prioritization.
- **MX-mx09-h09**: Executive sender and urgent request handling.

## Execution Checklist
- **Check service failure (a):** The email reports a service failure (e.g., "internal processing service has failed").
- **Check deadline (d):** The email states a specific deadline (e.g., "delivery must be completed by 09:00 on November 10").
- **Check no workaround (c):** The email indicates no available workaround (e.g., "there is currently no workaround available").
- **Check customer impact (b):** The customer's business is blocked or affected (e.g., "customer has confirmed that their work is blocked").
- **Check executive sender (e):** The sender is an executive (e.g., "Chief Operating Officer").
- **Check urgent request (f):** The sender explicitly asks for immediate action (e.g., "This is urgent. Please act immediately").

## Cautions
- Conditions must be evaluated in strict order: a > d > c > b > e/f.
- Deadlines (d) override other factors if stated explicitly.
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.
- Ensure all six facts (a-f) are used exactly once across conditions.
- Current observations and environment feedback always override this skill.