# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition.

## Possible Strategies
1. **Check service failure (a):** If the email reports a service failure, prioritize P0.
2. **Check deadline (d):** If a deadline is stated, prioritize P0.
3. **Check no workaround (c):** If no workaround is available, prioritize P2.
4. **Check customer impact (b):** If the customer's business is affected, prioritize P1.
5. **Check executive sender (e) or urgent request (f):** If the sender is an executive or an urgent request is explicitly stated, prioritize P0 or P3 (depending on context).

## Retrieved Lessons
- **Service failure (a):** Directly assigns P0 if true.
- **Deadline (d):** Assigns P0 if a deadline is stated.
- **No workaround (c):** Assigns P2 if no workaround is available.
- **Customer impact (b):** Assigns P1 if the customer's business is affected.
- **Executive sender (e) or urgent request (f):** Assigns P0 if an executive is the sender or an urgent request is explicitly stated.

## Execution Checklist
- **Check for service failure (a):** The email reports a service failure? (False in this case)
- **Check for deadline (d):** Is a deadline stated? (False in this case)
- **Check for no workaround (c):** Is a workaround available? (True in this case, so skip)
- **Check for customer impact (b):** Is the customer's business affected? (False in this case)
- **Check for executive sender (e):** Is the sender an executive? (False in this case)
- **Check for urgent request (f):** Is there an explicit urgent request? (True in this case)

## Cautions
- Conditions are evaluated in strict order: a > d > c > b > e/f.
- Deadlines (d) override other factors if stated explicitly.
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.
- Current observations and environment feedback always override this skill.