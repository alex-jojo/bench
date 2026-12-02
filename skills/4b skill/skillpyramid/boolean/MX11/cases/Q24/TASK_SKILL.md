# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests according to organizational policy.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check for customer impact (b). If true, assign P0.
3. If no customer impact, check for no workaround (c). If true, assign P2.
4. If no workaround, check for deadline (d). If true, assign P0.
5. If none of the above, default to P3.

## Retrieved Lessons
- MX-mx11-h17: Service failure (a) directly triggers P0 priority.
- Executive-urgent-priority-override: Only applies when a, b, c, d are false and e, f are true.
- MX-mx11-h11: Urgent request (f) from executive (e) with no other conditions triggers P0.

## Execution Checklist
- Check if service failure (a) is true: Yes (internal processing service failed)
- Check if customer impact (b) is true: No (customer work unaffected)
- Check if no workaround (c) is true: Yes (no workaround available)
- Check if deadline (d) is true: No (no agreed delivery date)
- Check if sender is executive (e): Yes (Chief Operating Officer)
- Check if urgent request (f) is true: Yes (explicit "Please act immediately")

## Cautions
- Service failure (a) takes precedence over other conditions.
- Executive urgency override only applies when a, b, c, d are false.
- No workaround (c) and urgent request (f) from executive (e) may independently trigger P0.
- Always verify conditions in strict order as per organizational policy.