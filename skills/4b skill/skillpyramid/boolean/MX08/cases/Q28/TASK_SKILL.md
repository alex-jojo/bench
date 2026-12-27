# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a hierarchical condition check, prioritizing service failures, customer impact, and other critical factors before applying defaults.

## Possible Strategies
1. Check for service failure (a) or deadline (d) first. If either is true, assign P0.
2. If not, check for customer impact (b) or executive sender (e). If either is true, assign P1.
3. If not, check for no workaround (c) or urgent request (f). If either is true, assign P2.
4. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx08-priority-determination**: Prioritizes service failures (a) over deadlines (d) and executive status (e). Urgent requests (f) only override other conditions if explicitly stated.

## Execution Checklist
- **Check condition a (service failure)**: The email reports "internal processing service has failed" → **true**.
- **Check condition d (deadline)**: No deadline mentioned → **false**.
- **Check condition b (customer impact)**: Customer confirms work is "proceeding normally" → **false**.
- **Check condition e (executive sender)**: Sender is a Project Specialist → **false**.
- **Check condition c (no workaround)**: Workaround is available → **false**.
- **Check condition f (urgent request)**: Sender asks to "follow up on the usual schedule" → **false**.

**Priority Assignment**: Since condition a is true, assign **P0** (Immediate action required).

## Cautions
- Conditions must be evaluated in strict order (a → b → c → default).
- Deadlines (d) and executive status (e) are not prioritized over service failures (a).
- Urgent requests (f) override other conditions only if explicitly stated in the email.
- Current observations and environment feedback always override this skill.