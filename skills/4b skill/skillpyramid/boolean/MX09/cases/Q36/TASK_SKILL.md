# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by checking conditions in sequence: service failure (a), deadline (d), no workaround (c), customer impact (b), executive sender (e), or urgent request (f). Assign priority P0, P1, P2, or P3 based on the first true condition.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if a deadline is stated (d). If true, assign P0.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If not, check if the customer's business is affected (b). If true, assign P1.
5. If not, check if the sender is an executive (e) or explicitly asks for urgent action (f). If true, assign P0 or P3.
6. If none of the above, assign P3.

## Retrieved Lessons
- **email-priority-determination**: Evaluates conditions in strict order (a → d → c → b → e/f) to determine priority.
- **MX-mx09-h06**: Delegates to the shared conditional evaluation framework for priority classification.
- **MX-mx09-h07**: Uses a structured framework for service failure, customer impact, and no workaround conditions.
- **MX-mx09-h09**: Evaluates service failure, customer impact, and urgent requests in sequence.

## Execution Checklist
- **Check service failure (a)**: Is the email reporting a service failure? (False in this case)
- **Check deadline (d)**: Is a deadline explicitly stated? (True: "delivery must be completed by 09:00 on November 10")
- **Check no workaround (c)**: Is there no workaround available? (True: "There is currently no workaround available for this request")
- **Check customer impact (b)**: Is the customer's business affected? (True: "customer has confirmed that their work is blocked and cannot proceed for now")
- **Check executive sender (e) or urgent request (f)**: Is the sender an executive? (False: "Project Specialist"). Is there an explicit urgent request? (True: "This is urgent. Please act immediately...")

## Cautions
- Conditions must be evaluated in strict order: a > d > c > b > e/f.
- Deadlines (d) override other factors if stated explicitly.
- Executive status (e) and urgent requests (f) are only considered if no higher-priority conditions apply.
- Current observations and environment feedback always override this skill.