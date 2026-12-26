# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority based on service failure, customer impact, workaround availability, deadline, executive sender, and urgent request conditions.

## Possible Strategies
1. Check for service failure (a) → P0.
2. Else check for customer impact (b) → P0.
3. Else check for no workaround (c) → P2.
4. Else check for deadline (d) → P0.
5. Else check if executive sender (e) and urgent request (f) are true → P2.
6. Else default to P3.

## Retrieved Lessons
- **MX-mx11-h17**: Service failure, customer impact, workaround, and deadline conditions.
- **MX-mx11-h11**: Executive sender and urgent request conditions with override logic.
- **MX-mx11-h19**: Service failure, customer impact, workaround, and deadline conditions.
- **executive-urgent-priority-override**: Override logic for executive urgency when no other conditions apply.

## Execution Checklist
- **Check a (service failure)**: If true, set priority to P0.
- **Check b (customer impact)**: If true, set priority to P0.
- **Check c (no workaround)**: If true, set priority to P2.
- **Check d (deadline)**: If true, set priority to P0.
- **Check e (executive sender) and f (urgent request)**: If both true, set priority to P2.
- **Default**: If none of the above, set priority to P3.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d → e/f override).
- Avoid conflating executive sender (e) with urgent request (f) unless both are true.
- Current observations and environment feedback always override this skill.