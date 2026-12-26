# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policy conditions related to service failure, customer impact, workaround, deadline, executive sender, and urgent request.

## Possible Strategies
1. Check for service failure (a): If true, set to P0.
2. Check for customer impact (b) and no workaround (c): If both true, set to P0.
3. Check for deadline (d) and (executive sender (e) OR urgent request (f)): If true, set to P0.
4. Default to P3 if none of the above conditions apply.

## Retrieved Lessons
- **MX-mx11-h17**: Prioritizes P0 when service failure (a), customer impact (b), or no workaround (c) is present.
- **executive-urgent-priority-override**: Overrides to P2 only when executive sender (e) and urgent request (f) are true with no other conditions.

## Execution Checklist
- **Check a**: Service failure? (False: "internal processing service is running normally")
- **Check b AND c**: Customer's business affected (True) and no workaround available (True) → **Set to P0**
- **Check d AND (e OR f)**: Deadline (True) and executive sender (True) → Not evaluated as first condition is met
- **Default**: P3 (not applicable here)

## Cautions
- Conditions are evaluated in strict order: a → (b AND c) → (d AND e OR f)
- Executive urgency override (P2) only applies when no other conditions are met (a, b, c, d = false and e, f = true)
- Deadline (d) and executive sender (e) do not override (b AND c) if the first condition is met
- "Follow usual schedule" (f = false) negates urgent request even with a deadline