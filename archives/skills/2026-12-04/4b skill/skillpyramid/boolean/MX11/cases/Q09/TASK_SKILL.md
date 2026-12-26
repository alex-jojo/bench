# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails based on specific conditions related to service failure, customer impact, workaround, deadline, executive sender, and urgent request, including delegation to executive urgency override logic.

## Possible Strategies
Evaluate the email's content against the six conditions (a-f) in order. The first true condition determines the priority. If no conditions are met, default to P3.

## Retrieved Lessons
- **MX-mx11-h17**: Prioritizes P0 if service failure (a), customer impact (b), or no workaround (c) is true.
- **MX-mx11-h19**: Prioritizes P0 if deadline (d) is true, or P2 if urgent request (f) is true and no other conditions apply.
- **MX-mx11-h05-revised**: Overrides standard rules if executive sender (e) and urgent request (f) are true with no other conditions.
- **MX-mx11-h11**: Prioritizes P0 for service failure (a) or deadline (d), or P2 for executive urgency override.
- **MX-mx11-h08**: Uses a strict order of conditions (a, b, c, d, e, f) to determine priority.

## Execution Checklist
1. **Check condition a (service failure)**: The email states the internal processing service has failed. → **True**
2. **Check condition b (customer impact)**: The customer's work is blocked. → **True**
3. **Check condition c (no workaround)**: A workaround is available. → **False**
4. **Check condition d (deadline)**: Delivery must be completed by 09:00 on November 10. → **True**
5. **Check condition e (executive sender)**: Sender is the COO (executive). → **True**
6. **Check condition f (urgent request)**: Sender asks to follow the usual schedule. → **False**

**Priority Determination**: The first true condition is **a (service failure)**, so the priority is **P0**.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f). Deadlines and executive senders take precedence over customer impact or workarounds.
- Urgent requests override standard deadlines only when no other conditions apply.
- Executive urgency override logic (e and f) only applies when a, b, c, d are false.