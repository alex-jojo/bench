# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policy conditions related to service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests.

## Possible Strategies
1. Check for service failure (a) - if true, assign P0.
2. If no service failure, check for customer impact (b) - if true, assign P0.
3. If no service failure or customer impact, check for no workaround (c) - if true, assign P2.
4. If no service failure, customer impact, or workaround, check for deadline (d) - if true, assign P0.
5. If none of the above, check if sender is executive (e) and explicitly requests urgent action (f) - if true, assign P2.
6. Default to P3 if none of the conditions apply.

## Retrieved Lessons
- **MX-mx11-h17**: Prioritize P0 for service failure (a) or deadline (d).
- **MX-mx11-h05-revised**: Assign P2 if executive (e) and urgent request (f) with no other conditions.
- **executive-urgent-priority-override**: Apply P2 override only when e and f are true with a, b, c, d false.

## Execution Checklist
- **Check service failure (a)**: The email states "internal processing service has failed" → **true**.
- **Check customer impact (b)**: The customer confirms work is unaffected → **false**.
- **Check no workaround (c)**: "There is currently no workaround available" → **true**.
- **Check deadline (d)**: "Delivery must be completed by 09:00 on November 10" → **true**.
- **Check executive sender (e)**: Sender is "Project Specialist" → **false**.
- **Check urgent request (f)**: "This is urgent. Please act immediately" → **true**.

**Priority Assignment**:
- Since **a (service failure)** is true, priority is immediately set to **P0**. Other conditions (d, f) are secondary in this ordered evaluation.

## Cautions
- Conditions are evaluated in strict order: a → b → c → d → e/f.
- Executive urgency override (P2) only applies when a, b, c, d are false and e/f are true.
- Environment feedback always overrides skill logic. If the service failure is disputed, re-evaluate a.