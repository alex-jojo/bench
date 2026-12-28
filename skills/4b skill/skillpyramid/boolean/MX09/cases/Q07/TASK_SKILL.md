# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition.

## Possible Strategies
1. **Check service failure (a):** If the email reports a service failure, prioritize P0.
2. **Check deadline (d):** If a deadline is explicitly stated, prioritize P0.
3. **Check no workaround (c):** If no workaround is available, prioritize P2.
4. **Check customer impact (b):** If the customer's business is affected, prioritize P1.
5. **Check executive sender (e) or urgent request (f):** If the sender is an executive or an urgent request is made, prioritize P0 (if no higher-priority conditions apply) or P3 (if no higher-priority conditions apply).
6. **Default:** If none of the above conditions apply, prioritize P3.

## Retrieved Lessons
- **email-priority-determination:** Condition logic and priority mapping.
- **MX-mx09-h06:** Deadline evaluation overrides other factors if stated explicitly.
- **MX-mx09-h07:** No workaround available (c) maps to P2.
- **MX-mx09-h09:** Urgent request (f) is only considered if no higher-priority conditions apply.

## Execution Checklist
- **Check service failure (a):** Is the email reporting a service failure? (False in this case)
- **Check deadline (d):** Is a deadline explicitly stated? (False in this case)
- **Check no workaround (c):** Is there currently no workaround available? (True in this case)
- **Check customer impact (b):** Is the customer's business affected? (False in this case)
- **Check executive sender (e):** Is the sender an executive? (False in this case)
- **Check urgent request (f):** Is there an explicit request for urgent action? (False in this case)

## Cautions
- Conditions must be checked in strict order: a → d → c → b → e/f.
- Deadlines (d) override other factors if stated explicitly.
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.
- Current observations and environment feedback always override this skill.