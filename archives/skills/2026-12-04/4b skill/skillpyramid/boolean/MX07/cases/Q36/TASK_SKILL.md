# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workarounds, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If none of a, b, c are true, evaluate deadlines (d), sender role (e), and urgent requests (f) in order.

## Retrieved Lessons
- **Customer impact (b)** directly triggers P1 (MX-mx07-h05, MX-mx07-h10).
- **Deadline (d)** or **executive sender (e)** override if a, b, c are false (MX-mx07-h08).
- **Urgent request (f)** only applies if a, b, c are false (MX-mx07-h08).
- **No workaround (c)** triggers P2 if a and b are false (MX-mx07-h11).

## Execution Checklist
- **Check a (service failure):** Is the internal service running normally? (False in this case)
- **Check b (customer affected):** Is the customer's work blocked? (True)
- **Check c (no workaround):** Is there no available workaround? (True)
- **Check d (deadline):** Is there a stated deadline? (True)
- **Check e (executive sender):** Is the sender an executive? (False)
- **Check f (urgent request):** Does the sender explicitly ask for urgent action? (True)

## Cautions
- Conditions are evaluated in strict order (a → b → c). Deadlines and sender role only apply if a, b, c are false.
- Urgent requests (f) override usual schedules but are only relevant if a, b, c are false.
- The presence of multiple true conditions (e.g., b and d) does not override the first true condition in the ordered list.