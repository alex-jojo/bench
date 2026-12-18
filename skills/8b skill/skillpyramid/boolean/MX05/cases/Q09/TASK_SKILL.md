# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure, executive sender, and urgent business impact conditions in sequence according to organizational policy.

## Possible Strategies
1. Check for service failure (a) using the service-failure-p0-trigger skill
2. If service failure is confirmed, assign P0 immediately
3. If no service failure, check if sender is executive (e) for P0
4. If no executive sender, evaluate business impact (b), deadline (d), or urgent request (f) for P1/P2
5. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- Service failure (a) triggers P0 regardless of other conditions
- Executive sender (e) can trigger P0 if no service failure
- Deadline (d) and business impact (b) trigger P1 if no service failure
- Urgent request (f) overrides deadline (d) for P1

## Execution Checklist
1. Confirm service failure (a) via technical team confirmation
2. Check sender role (e) - Chief Operating Officer is an executive
3. Verify deadline (d) - November 10 at 09:00
4. Confirm business impact (b) - customer work blocked
5. Check workaround availability (c) - workaround available
6. Evaluate urgent request (f) - "Please follow up on the usual schedule" indicates no urgent request

## Cautions
- Service failure (a) takes precedence over all other conditions
- Executive sender (e) only triggers P0 if no service failure
- Deadline (d) is only relevant if no service failure
- Workaround availability (c) only affects priority if business impact (b) is present
- "Follow usual schedule" indicates no urgent request (f)

Current observations and environment feedback always override this skill.