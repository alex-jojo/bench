# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a hierarchical condition check, prioritizing service failures, customer impact, and other critical factors before applying defaults.

## Possible Strategies
1. Check for service failure (a) or deadline (d) first. If either is true, assign P0.
2. If not, check for customer impact (b) or executive sender (e) to assign P1.
3. If not, check for no workaround (c) or urgent request (f) to assign P2.
4. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx08-priority-determination**: Prioritizes service failures (a) over deadlines (d) and executive status (e). Deadlines and executive status only apply if service failure is not present.

## Execution Checklist
- **Check service failure (a)**: The email reports a service failure (internal processing service has failed) → **True**. Assign **P0**.
- **Check customer impact (b)**: Customer's business is unaffected → **False**.
- **Check no workaround (c)**: Workaround is available → **False**.
- **Check deadline (d)**: No agreed delivery date → **False**.
- **Check executive sender (e)**: Sender is an executive → **True**, but overridden by service failure (a).
- **Check urgent request (f)**: Request to follow usual schedule → **False**.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f). Service failures (a) override deadlines (d) and executive status (e).
- Deadlines (d) and executive status (e) are not prioritized over service failures (a).
- Urgent requests (f) only apply if explicitly stated in the email (e.g., "urgent action required").
- Current observations and environment feedback always override this skill.