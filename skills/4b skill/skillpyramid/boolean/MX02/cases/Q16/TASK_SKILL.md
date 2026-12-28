# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify an email's priority (P0-P3) based on sender role, urgency, customer impact, and service status.

## Possible Strategies
1. Check if the email reports a service failure (a).
2. Check if the customer's business is affected (b).
3. Check if no workaround is available (c).
4. If none of the above, evaluate the default conditions (d, e, f).

## Retrieved Lessons
- Urgent requests (f) override other conditions (MX-mx02-h20).
- Customer impact (b) takes precedence over service failure (a) (MX-mx02-h08).
- Workaround availability (c) affects priority (MX-mx02-h09).

## Execution Checklist
- **Check a**: Is the email reporting a service failure? (False in this case)
- **Check b**: Is the customer's business affected? (True - customer work is blocked)
- **Check c**: Is no workaround available? (False - workaround is available)
- **Check d**: Is there a stated deadline? (False - no deadline agreed)
- **Check e**: Is the sender an executive? (False - Project Specialist)
- **Check f**: Does the sender explicitly ask for urgent action? (True - "This is urgent. Please act immediately")

## Cautions
- Conditions must be evaluated in order (a → b → c).
- Default applies only if a, b, c are all false.
- Urgent requests (f) take precedence over other conditions.