# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a priority level (P0-P3) to an email based on the first true condition among service failure, customer impact, no workaround, or deadline, with a default of P3 if none apply.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P2.
2. If not, check if the customer's business is affected (b). If true, assign P0.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If none apply, use the default P3.

## Retrieved Lessons
- MX-mx12-h04: Correct priority is P2 when no workaround is available (c).
- MX-mx12-h11: Prioritize based on service failure (a), customer impact (b), or deadline (d).
- MX-mx12-h13: Assign P2 for service failure if customer is unaffected and sender is executive.

## Execution Checklist
- Check if the email reports a service failure (a): True (internal processing service failed).
- Check if the customer's business is affected (b): True (customer's work is blocked).
- Check if no workaround is available (c): False (workaround is available).
- Check if a deadline is stated (d): True (delivery must be completed by 09:00 on November 10).
- Check if sender is executive (e): False (sender is a Project Specialist).
- Check if urgent action is requested (f): False (sender asks to follow usual schedule).

## Cautions
- Prioritize based on the first true condition in order: a → b → c → d.
- Deadlines (d) are always urgent, but only if no other conditions are met.
- Executive sender (e) or urgent request (f) can override other conditions.
Current observations and environment feedback always override this skill.