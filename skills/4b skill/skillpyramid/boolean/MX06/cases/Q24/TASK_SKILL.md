# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If a and b are false, check if no workaround is available (c). If true, assign P2.
4. If all three conditions are false, assign P3.

## Retrieved Lessons
- **MX-mx06-h12**: Service failure (a) takes precedence over other conditions. If a is true, priority is P0.
- **MX-mx06-h15**: Customer impact (b) determines P1 if a is false.
- **MX-mx06-h20**: No workaround (c) determines P2 if a and b are false.
- **MX-mx06-h06**: Executive sender (e) and urgent request (f) influence priority if a, b, c are false.
- **MX-mx06-h10**: Deadline (d) and urgent request (f) override a if applicable.

## Execution Checklist
- **Check a (service failure)**: The email reports a service failure? Yes (internal processing service failed).
- **Check b (customer's business affected)**: The customer's work is unaffected? Yes (confirmed proceeding normally).
- **Check c (no workaround available)**: No workaround is available? Yes (explicitly stated).
- **Check d (deadline)**: A deadline is stated? No (no agreed date or completion deadline).
- **Check e (executive sender)**: Sender is an executive? Yes (Chief Operating Officer).
- **Check f (urgent request)**: Sender explicitly asks for urgent action? Yes ("This is urgent. Please act immediately...").

## Cautions
- **Priority hierarchy**: Always evaluate conditions in order (a → b → c). If a is true, it overrides other factors.
- **Urgent request (f)**: Only applies if a, b, c are false. In this case, a is true, so f does not override.
- **Customer impact (b)**: Even if b is false, a true service failure still warrants P0.
- **Default (P3)**: Only applies if a, b, c are all false. In this case, a is true, so P3 is not applicable.

Current observations and environment feedback always override this skill.