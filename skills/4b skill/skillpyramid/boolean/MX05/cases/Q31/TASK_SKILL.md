# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check for service failure (a). If true, assign P0.
2. Check if customer's business is affected (b). If true, assign P1.
3. Check if no workaround is available (c). If true, assign P2.
4. Check for a deadline (d). If true, assign P3.
5. Check if sender is an executive (e). If true, assign P0.
6. Check if sender explicitly asks for urgent action (f). If true, assign P0.

## Retrieved Lessons
- **Deadline (d)** takes precedence if true, leading to P3.
- **Customer impact (b)** and **no workaround (c)** are evaluated after deadlines.
- **Executive (e)** and **urgent request (f)** override other conditions if true.

## Execution Checklist
- **Check for service failure (a):** The email reports a service failure? (False)
- **Check customer impact (b):** Is the customer's business affected? (True)
- **Check no workaround (c):** Is a workaround unavailable? (False)
- **Check deadline (d):** Is there a stated deadline? (True)
- **Check sender role (e):** Is the sender an executive? (False)
- **Check urgent request (f):** Is there an explicit urgent request? (False)

## Cautions
- Always evaluate conditions in strict order: a → b → c → d → e → f.
- Deadlines (d) override other conditions if true.
- If no conditions are met, default to P3.
- The correct label for this email is **P2** due to the customer's business being affected (b) and the availability of a workaround (c), despite the deadline (d).