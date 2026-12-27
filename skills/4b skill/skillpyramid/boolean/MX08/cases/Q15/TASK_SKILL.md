# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a hierarchical condition check, prioritizing service failures, customer impact, and other critical factors before applying defaults.

## Possible Strategies
1. Check for service failure (a) or deadline (d) to assign P0.
2. If not, check for customer impact (b) or executive sender (e) to assign P1.
3. If not, check for no workaround (c) or urgent request (f) to assign P2.
4. Default to P3 if none of the above conditions are met.

## Retrieved Lessons
- **MX-mx08-priority-determination**: Uses service failure (a), customer impact (b), deadline (d), executive status (e), urgent request (f), and no workaround (c) to determine priority.

## Execution Checklist
- **Check service failure (a)**: The email states the internal processing service is running normally → **False**.
- **Check customer impact (b) and deadline (d)**: The customer's work is blocked (b = True) and there is a deadline of 09:00 on November 10 (d = True) → **True**. Assign **P1**.
- **Check no workaround (c) and executive status (e)**: No workaround is available (c = True) and the sender is an executive (e = True) → **True**. However, since P1 was already assigned, this step is not executed.
- **Default (P3)**: Not applicable as P1 was assigned.

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are evaluated exactly once across the three conditions.
- Conditions are evaluated in strict order (1 → 2 → 3).
- Deadlines (d) and executive status (e) are not prioritized over service failures (a).
- Urgent requests (f) override other conditions only if explicitly stated in the email.

Current observations and environment feedback always override this skill.