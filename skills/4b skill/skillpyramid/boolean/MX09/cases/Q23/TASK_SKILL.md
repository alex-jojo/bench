# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition.

## Possible Strategies
1. Check for service failure (a). If true, assign P0.
2. Else, check for a deadline (d). If true, assign P0.
3. Else, check if no workaround is available (c). If true, assign P2.
4. Else, check if customer's business is affected (b). If true, assign P1.
5. Else, check if sender is an executive (e) or urgent request (f). If true, assign P0 or P3.
6. Else, assign default priority P3.

## Retrieved Lessons
- **email-priority-determination**: Evaluates conditions in order (a → d → c → b → e/f) and assigns priority based on the first true condition.
- **MX-mx09-h06**: Delegates to the shared conditional evaluation framework for priority determination.
- **MX-mx09-h09**: Uses a structured framework for service failure, customer impact, and urgent requests.

## Execution Checklist
- **Check service failure (a)**: The email reports a service failure (true).
- **Check deadline (d)**: The email states a deadline (true).
- **Check no workaround (c)**: No workaround is available (true).
- **Check customer impact (b)**: Customer's business is affected (true).
- **Check executive sender (e) or urgent request (f)**: Sender is a Project Specialist (not executive), but the email explicitly requests urgent action (true).

## Cautions
- Conditions are evaluated in strict order: a > d > c > b > e/f.
- Deadlines (d) override other factors if stated explicitly.
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.
- Current observations and environment feedback always override this skill.