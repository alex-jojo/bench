# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the priority of an email based on service failure, customer impact, workaround availability, deadline, sender role, and urgency requests.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P1.
3. If no service failure or customer impact, check if no workaround is available (c). If true, assign P2.
4. If none of the above, check for a deadline (d) or urgent request (f). If true, assign P0.
5. If none of the above, default to P3.

## Retrieved Lessons
- **MX-mx04-h06**: Service failure (a) directly maps to P0.
- **MX-mx04-h05**: Executive sender (e) overrides other conditions, but this email's sender is not executive.
- **MX-mx04-h01**: Executive status (e) alone can set priority to P1, but this email's sender is not executive.
- **MX-mx04-h04**: Urgent request (f) and deadline (d) can set priority to P0, but this email lacks a deadline.

## Execution Checklist
- **Check for service failure (a)**: "Internal processing service has failed" → **True**.
- **Check for customer impact (b)**: "Customer has confirmed their work is unaffected" → **False**.
- **Check for no workaround (c)**: "Workaround is available" → **False**.
- **Check for deadline (d)**: "No agreed delivery date" → **False**.
- **Check for executive sender (e)**: "Project Specialist" → **False**.
- **Check for urgent request (f)**: "This is urgent. Please act immediately" → **True**.

**Priority Determination**: 
- First true condition is **a (service failure)** → Assign **P0**.

## Cautions
- Ensure conditions are evaluated in order. Default applies only if no conditions are met.
- Executive status (e) and urgent request (f) are critical for priority determination.
- The email's urgent request (f) is true, but since service failure (a) is the first true condition, P0 is the correct priority.
- Always verify the email content against the exact conditions as defined in the task.