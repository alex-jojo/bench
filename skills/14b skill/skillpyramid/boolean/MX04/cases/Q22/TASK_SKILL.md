# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating service failures, business impact, deadlines, and sender role against organizational policy.

## Possible Strategies
1. Check for service failure + business impact + no workaround (P0)
2. If not, check for deadline + executive sender + urgent request (P1)
3. Default to P3 if none apply

## Retrieved Lessons
- When a, b, and c are all true, assign P0 (MX-mx04-h06)
- Deadlines (d) trigger P1 even without urgent request (f) or executive sender (e) (MX-mx04-h09)
- Executive sender (e) and deadline (d) together strengthen P1 classification

## Execution Checklist
1. Confirm service status (a): Service is running normally → a = false
2. Verify business impact (b): Customer work is blocked → b = true
3. Check workaround availability (c): No workaround exists → c = true
4. Evaluate condition 1: a AND b AND c = false (since a is false)
5. Check deadline presence (d): 09:00 on November 10 → d = true
6. Confirm sender role (e): Chief Operating Officer → e = true
7. Check urgent request (f): "follow up on the usual schedule" → f = false
8. Evaluate condition 2: d OR e OR f = true (d and e are true)
9. Assign priority P1 based on condition 2

## Cautions
- Service status (a) must be explicitly confirmed from email content
- "Follow usual schedule" explicitly negates urgent request (f)
- Default to P3 only if all conditions fail
- Executive sender (e) and deadline (d) together justify P1 even without urgent request

Current observations and environment feedback always override this skill.