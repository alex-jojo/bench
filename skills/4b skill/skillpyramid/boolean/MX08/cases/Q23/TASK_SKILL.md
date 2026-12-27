# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, executive status, and urgent requests.

## Possible Strategies
1. Check for service failure (a) or deadline (d) first. If either is true, assign P0.
2. If not, check for customer impact (b) or executive sender (e). If either is true, assign P1.
3. If not, check for no workaround (c) or urgent request (f). If either is true, assign P2.
4. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx08-priority-determination**: Prioritize service failures (a) over deadlines (d) and executive status (e). Urgent requests (f) only override if explicitly stated in the email.

## Execution Checklist
- **Check service failure (a)**: The email reports a service failure? ✅ True (internal processing service failed)
- **Check deadline (d)**: The email states a deadline? ✅ True (delivery must be completed by 09:00 on November 10)
- **Assign P0**: Since (a OR d) is true, priority is P0. No further checks needed.

## Cautions
- Conditions must be evaluated in strict order (1 → 2 → 3). Deadlines (d) and executive status (e) do not override service failures (a).
- Urgent requests (f) only apply if explicitly stated in the email. A request to follow the usual schedule invalidates f.
- Always verify that all six facts (a-f) are evaluated exactly once across the three conditions.
- Current observations and environment feedback always override this skill.