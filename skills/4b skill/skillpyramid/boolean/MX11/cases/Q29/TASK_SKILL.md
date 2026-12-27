# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on organizational criteria, evaluating service status, customer impact, workarounds, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate conditions in order: a (service failure), b (customer impact), c (no workaround), d (deadline), f (urgent request). Assign priority based on first true condition; default to P3 if none apply.

## Retrieved Lessons
- **Condition c (no workaround)** maps to **P2** when true, but is false here.
- **Condition f (urgent request)** maps to **P0** when true, but is false here.
- **Default priority (P3)** applies when no conditions are true.

## Execution Checklist
1. **Check service failure (a):** The email states the service is running normally → **False**.
2. **Check customer impact (b):** The customer confirms work is unaffected → **False**.
3. **Check no workaround (c):** A workaround is explicitly available → **False**.
4. **Check deadline (d):** No deadline is mentioned → **False**.
5. **Check urgent request (f):** The sender requests to follow the usual schedule → **False**.
6. **Default to P3:** All conditions are false → **P3**.

## Cautions
- Default to P3 only when no conditions apply.
- Urgent requests (f) override deadlines (d) when both are true.
- Executive role (e) is irrelevant here as the sender is not an executive.
- Always prioritize the first true condition in the ordered checks.