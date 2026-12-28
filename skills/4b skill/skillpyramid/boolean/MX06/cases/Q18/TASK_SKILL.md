# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check for service failure (a). If true, assign P0.
2. If a is false, check if customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If none of the above, evaluate deadlines (d), executive sender (e), or explicit urgency (f). If any are true, assign P2; otherwise, assign P3.

## Retrieved Lessons
- **MX-mx06-h14**: Service failure (a) takes precedence over other factors. Even if customer is affected (b) or workaround exists (c), a determines priority.
- **MX-mx06-h10**: Deadlines (d) and urgent requests (f) override service failure (a) if explicitly stated. However, in this case, a is true and takes precedence.
- **MX-mx06-h20**: Service failure (a) is the highest priority. Deadlines (d) only apply if a is false.

## Execution Checklist
1. **Check service failure (a)**: The email states the internal processing service has failed. → **True**.
2. **Check customer impact (b)**: The customer's work is blocked. → **True**, but a is true and takes precedence.
3. **Check workaround availability (c)**: A workaround is available. → **False**.
4. **Check deadline (d)**: Delivery must be completed by 09:00 on November 10. → **True**, but a is true and takes precedence.
5. **Check sender role (e)**: Sender is a Project Specialist, not an executive. → **False**.
6. **Check urgent request (f)**: Sender asks to follow the usual schedule. → **False**.

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).
- Deadlines (d) and executive roles (e) only override earlier conditions if they are false.
- If a is true, prioritize P0 regardless of other factors.
- The presence of a workaround (c) or unaffected customer (b) does not negate a true service failure (a).