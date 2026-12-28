# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition.

## Possible Strategies
1. Check for service failure (a): If true, assign P0.
2. Else check deadline (d): If true, assign P0.
3. Else check no workaround (c): If true, assign P2.
4. Else check customer impact (b): If true, assign P1.
5. Else check executive sender (e) or urgent request (f): If true, assign P0 or P3.
6. Default: Assign P3.

## Retrieved Lessons
- **email-priority-determination**: Evaluates conditions in strict order (a → d → c → b → e/f) and assigns priority based on first true condition.
- **MX-mx09-h06**: Delegates to shared conditional evaluation framework for service failure, deadline, no workaround, customer impact, executive sender, and urgent request conditions.
- **MX-mx09-h09**: Uses structured framework to evaluate service failure, customer impact, no workaround, deadline, executive sender, and urgent request conditions.

## Execution Checklist
- **Check service failure (a)**: The email reports a service failure (true).
- **Check deadline (d)**: No deadline stated (false).
- **Check no workaround (c)**: Workaround is available (false).
- **Check customer impact (b)**: Customer's business is unaffected (false).
- **Check executive sender (e)**: Sender is an executive (true), but a is already true, so this condition is not evaluated.
- **Default**: None of the conditions apply (false).

## Cautions
- Conditions are evaluated in strict order: a > d > c > b > e/f.
- Deadlines (d) override other factors if stated explicitly.
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.
- Current observations and environment feedback always override this skill.