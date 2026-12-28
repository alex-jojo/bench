# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Else, check if a deadline is stated (d). If true, assign P0.
3. Else, check if no workaround is available (c). If true, assign P2.
4. Else, check if the customer's business is affected (b). If true, assign P1.
5. Else, check if the sender is an executive (e) or an urgent request (f). If true, assign P0 or P3.
6. Default: Assign P3 if none of the conditions are met.

## Retrieved Lessons
- **email-priority-determination**: Uses a structured framework to evaluate conditions in order (a → d → c → b → e/f).
- **MX-mx09-h06**: Delegates to the standardized conditional evaluation framework for priority classification.
- **MX-mx09-h07**: Evaluates conditions in sequence (a → d → c → b → e/f) with strict order and overrides.

## Execution Checklist
- **Check service failure (a)**: The email states the internal processing service is running normally → false.
- **Check deadline (d)**: No agreed delivery date mentioned → false.
- **Check no workaround (c)**: A workaround is available → false.
- **Check customer impact (b)**: Customer's work is blocked → true. Assign **P1**.
- **Check executive sender (e) or urgent request (f)**: Sender is an executive, but no urgent request → false.

## Cautions
- Conditions are evaluated in strict order: a > d > c > b > e/f.
- Deadlines (d) override other factors if stated explicitly.
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.
- Current observations and environment feedback always override this skill.