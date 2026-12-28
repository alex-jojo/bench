# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failures, customer impact, workarounds, deadlines, sender role, and urgency.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If none of a, b, c are true, evaluate the default conditions (d, e, f) to assign P3.

## Retrieved Lessons
- **MX-mx04-h07**: No workaround (c) triggers P0 when service failure (a) is also true.
- **MX-mx04-h12**: No workaround (c) overrides urgency (f) and deadline (d) when service failure (a) is false.
- **MX-mx04-h19**: Default (d, e, f) applies when a, b, c are false, leading to P1.

## Execution Checklist
- **Check a (service failure)**: "Internal processing service has failed" → True → Assign **P0**.
- **Check b (customer affected)**: "Customer's work is unaffected" → False.
- **Check c (no workaround)**: "No workaround available" → True.
- **Check d (deadline)**: "Delivery must be completed by 09:00 on November 10" → True.
- **Check e (executive)**: "Sender is a Project Specialist" → False.
- **Check f (urgent request)**: "This is urgent. Please act immediately..." → True.

## Cautions
- **Service failure (a)** takes precedence over other conditions. If a is true, priority is P0.
- **No workaround (c)** is critical but only relevant if a is false.
- **Deadline (d)** and **urgent request (f)** may influence priority but are overridden by a or c.
- **Default (d, e, f)** applies only when a, b, c are false. In this case, a is true, so P0 is correct.

Current observations and environment feedback always override this skill.