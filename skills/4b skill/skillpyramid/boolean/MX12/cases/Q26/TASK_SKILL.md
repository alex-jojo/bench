# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P0.
3. If not, check if no workaround is available (c). If true, assign P1.
4. If not, check if a deadline is stated (d). If true, assign P0.
5. If not, check if the sender is an executive (e). If true, assign P0.
6. If not, check if the sender explicitly asks for urgent action (f). If true, assign P0.
7. If none of the above, assign P3.

## Retrieved Lessons
- Conditions must be evaluated in strict order: a → b → c → d → e → f.
- Urgent requests (f) override other factors when true.
- Service failures (a) and customer impact (b) are the highest priority factors.

## Execution Checklist
- **Check service failure (a):** Is the email reporting a service failure? (e.g., "internal processing service is running normally" → false)
- **Check customer impact (b):** Is the customer's business affected? (e.g., "customer has confirmed their work is unaffected" → false)
- **Check workaround availability (c):** Is no workaround available? (e.g., "we have verified that a workaround is available" → false)
- **Check deadline (d):** Is a deadline stated? (e.g., "we have not agreed on a delivery date" → false)
- **Check sender role (e):** Is the sender an executive? (e.g., "Project Specialist" → false)
- **Check urgent request (f):** Does the sender explicitly ask for urgent action? (e.g., "This is urgent. Please act immediately..." → true)

## Cautions
- Conditions are evaluated in strict order. Earlier conditions override later ones.
- If the sender is an executive (e) but the email reports a service failure (a), prioritize a.
- If the email includes a deadline (d) or urgent request (f), these may override other factors, but only if they are the first true condition.
- Always verify the email content against the exact conditions and default rules.