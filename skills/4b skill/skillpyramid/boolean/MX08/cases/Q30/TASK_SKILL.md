# Priority Determination Based on Email Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a hierarchical condition check, prioritizing service failures, deadlines, and other critical factors before applying defaults.

## Possible Strategies
1. Check for service failure (a) or deadline (d) first. If either is true, assign P0.
2. If not, check for customer impact (b) or executive sender (e) to assign P1.
3. If not, check for no workaround (c) or urgent request (f) to assign P2.
4. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx08-priority-determination**: Evaluates service failure, customer impact, workaround availability, deadlines, executive status, and urgent requests in a hierarchical order.

## Execution Checklist
- **Check service failure (a)**: The email states the internal processing service has failed. ✅
- **Check deadline (d)**: Both parties agreed delivery must be completed by 09:00 on November 10. ✅
- **First true condition**: Since (a OR d) is true, assign **P0** immediately. No further checks required.

## Cautions
- Conditions are evaluated in strict order (1 → 2 → 3). Once a condition is met, subsequent checks are skipped.
- Deadlines (d) and executive status (e) do not override service failures (a).
- Urgent requests (f) only affect priority if they are the first true condition.

Current observations and environment feedback always override this skill.