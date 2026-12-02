# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## Possible Strategies
1. Check for service failure (a): If true, assign P0.
2. Check if customer's business is affected (b): If true, assign P1.
3. Check if no workaround is available (c): If true, assign P2.
4. Check for deadline (d): If true, assign P0.
5. Check if sender is an executive (e): If true, assign P0.
6. Check if sender explicitly asks for urgent action (f): If true, assign P0.
7. Default: Assign P3 if none of the above conditions are true.

## Retrieved Lessons
- **MX-mx01-priority-determination**: Uses condition hierarchy for priority assignment, ensuring conditions are evaluated in strict order (a → b → c → d → e → f).

## Execution Checklist
- **Check a (Service failure)**: The email reports a service failure? (False)
- **Check b (Customer's business affected)**: The customer's work is blocked? (True)
- **Check c (No workaround available)**: A workaround is available? (False)
- **Check d (Deadline)**: Deadline of 09:00 on November 10 is stated? (True)
- **Check e (Executive sender)**: Sender is an executive? (True)
- **Check f (Urgent request)**: Sender asks for urgent action? (False, as they request to follow the usual schedule)

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Deadlines (d) and urgent requests (f) override lower-priority conditions if true.
- Default (P3) applies only when none of the conditions are true.
- Executive sender (e) and urgent request (f) are not part of the condition hierarchy but may influence the outcome if relevant.

Current observations and environment feedback always override this skill.