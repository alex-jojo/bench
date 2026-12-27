# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender role using a hierarchical condition check.

## Possible Strategies
1. Check for service failure (a) or deadline (d) - prioritize P0 if either is true
2. If not, check for customer impact (b) or executive sender (e) - prioritize P1 if either is true
3. If not, check for no workaround (c) or urgent request (f) - prioritize P2 if either is true
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- Service failures (a) and deadlines (d) take precedence over other factors
- Customer impact (b) and executive status (e) are prioritized over workarounds (c) and urgent requests (f)
- Deadlines (d) are evaluated as critical even if the sender is not an executive
- Urgent requests (f) require explicit mention of "immediate action" or "urgent" in the email

## Execution Checklist
- Check if the email reports a service failure (a): Yes (internal processing service failed)
- Check if the email states a deadline (d): Yes (delivery must be completed by 09:00 on November 10)
- Since condition 1 (a OR d) is true, assign **P0** priority
- Verify that no higher priority condition overrides this decision
- Confirm that the sender is not an executive (e: false) and no urgent request (f: false) is explicitly stated

## Cautions
- Deadlines (d) take precedence over customer impact (b) and executive status (e)
- Workarounds (c) are only considered if no higher priority condition is met
- "Follow the usual schedule" in the email indicates f is false
- Always verify that the first true condition in the hierarchy is correctly applied
- Current observations and environment feedback always override this skill