# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify an email into priority levels P0-P3 based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check for service failure (a) and customer impact (b). If either is true, prioritize based on these.
2. If no service failure or customer impact, check for workaround availability (c). If no workaround, prioritize P2.
3. If no workaround, check for deadlines (d) or sender as executive (e). Deadlines take precedence.
4. If no deadline or executive, check for urgent request (f). If urgent, prioritize P0.
5. If none of the above, default to P3.

## Retrieved Lessons
- **Deadline (d)** and **executive (e)** increase urgency but are secondary to service failure (a) or customer impact (b).
- **No workaround (c)** directly maps to P2.
- **Urgent request (f)** overrides other factors if explicitly stated.
- **Service failure (a)** and **customer impact (b)** are primary triggers for P0.

## Execution Checklist
1. **Service Failure (a)**: Is the internal processing service reported as failed? ✅ Yes.
2. **Customer Impact (b)**: Is the customer's work blocked? ✅ Yes.
3. **Workaround Availability (c)**: Is a workaround available? ❌ No (email states "available", so this is false).
4. **Deadline (d)**: Is there a stated deadline? ✅ Yes (09:00 on November 10).
5. **Executive Sender (e)**: Is the sender an executive? ✅ Yes (Chief Operating Officer).
6. **Urgent Request (f)**: Does the sender explicitly ask for urgent action? ❌ No (requests to follow the usual schedule).

## Cautions
- **Workaround Availability (c)** is critical: if false, prioritize P2.
- **Deadline (d)** and **executive (e)** are secondary to service failure (a) or customer impact (b).
- **Urgent Request (f)** overrides other factors if explicitly stated.
- Always evaluate conditions in order: a → b → c → d → e → f.
- If no conditions are met, default to P3.