# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, business impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If c is false, check for deadlines (d), executive sender (e), or explicit urgency (f). If any are true, assign P2.
5. If none of the above conditions are true, assign P3.

## Retrieved Lessons
- **MX-mx06-h14**: Service failure (a) takes precedence over other factors. If a is true, assign P0 regardless of other conditions.
- **MX-mx06-h20**: Deadlines (d) and schedule follow-up (f) are only relevant if a, b, or c are false.
- **MX-mx06-h10**: Executive sender (e) and deadline (d) together may override service failure (a) if a is false, but a is checked first.

## Execution Checklist
- **Check a (Service failure)**: Is the email reporting a service failure? If true, assign P0.
- **Check b (Customer affected)**: Is the customer's business impacted? If true, assign P1.
- **Check c (No workaround)**: Is no workaround available? If true, assign P2.
- **Check d (Deadline)**: Is there a stated deadline? If true and a/b/c are false, assign P2.
- **Check e (Executive sender)**: Is the sender an executive? If true and a/b/c are false, assign P2.
- **Check f (Urgent request)**: Does the sender explicitly ask for urgent action? If true and a/b/c are false, assign P2.
- **Default to P3**: If none of the above conditions are true, assign P3.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f). Earlier conditions override later ones.
- Deadlines (d) and executive status (e) only override if a, b, or c are false.
- Explicit urgency (f) is only relevant if a/b/c are false.
- The presence of a workaround (c) or unaffected customer (b) does not negate a service failure (a) if a is true.