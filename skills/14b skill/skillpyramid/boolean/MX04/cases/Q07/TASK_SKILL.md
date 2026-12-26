# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using condition evaluation hierarchy: critical failure > urgency signals > default

## Possible Strategies
1. Check for service failure + business impact + no workaround → P0
2. If not, check for deadline + executive sender + urgent request → P1
3. Default to P3 if none apply

## Retrieved Lessons
- When a (service failure), b (business impact), and c (no workaround) are all true, assign P0 regardless of other factors (MX-mx04-h06)
- If all conditions are false, default to P3 (MX-mx04-h05)
- Executive sender (e) and urgent request (f) only trigger P1 when combined with deadline (d) (priority-evaluation-framework)

## Execution Checklist
1. Check if service failure (a) is reported
2. Verify if customer business is affected (b)
3. Confirm if no workaround exists (c)
4. If a, b, and c are all true → assign P0
5. Else, check if deadline (d), executive sender (e), or urgent request (f) are present
6. If any of d, e, or f are true → assign P1
7. If none apply → assign default P3

## Cautions
- Requires explicit deadline statements for P1
- Sender role affects urgency interpretation (executives have higher weight)
- Must avoid assuming urgency from absence of deadline
- "Follow usual schedule" explicitly negates urgent request (f)

Current observations and environment feedback always override this skill.