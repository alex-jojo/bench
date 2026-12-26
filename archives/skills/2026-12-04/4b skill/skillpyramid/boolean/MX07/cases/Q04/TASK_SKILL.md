# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email (P0-P3) based on service failure, customer impact, workaround availability, and organizational policy.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P1.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If none of the above, default to P3.

## Retrieved Lessons
- **MX-mx07-h20**: Service failure (a) takes precedence over other factors. If a is true, assign P0.
- **MX-mx07-h08**: Executive sender (e) and deadline (d) override conditions if true, but only when a, b, c are false.
- **MX-mx07-h05**: Customer impact (b) directly assigns P1 if true.

## Execution Checklist
1. **Check service failure (a)**: The email states "internal processing service has failed" → **True**.
2. **Check customer impact (b)**: Customer confirmed work is blocked → **True**, but a is already true.
3. **Check workaround availability (c)**: "Workaround is available" → **False**.
4. **Check deadline (d)**: No agreed date → **False**.
5. **Check executive sender (e)**: Sender is COO → **True**, but a is true.
6. **Check urgent request (f)**: "Act immediately" → **True**, but a is true.

## Cautions
- Conditions are evaluated in strict order (a → b → c). Executive status (e) and deadline (d) only override if a, b, c are all false.
- If a service failure (a) is reported, priority is P0 regardless of other factors.
- Default (P3) applies only when a, b, c are all false.