# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policies and email content facts.

## Possible Strategies
1. Check for service failure (a) and business impact (b) or no workaround (c) - prioritize P0 if true
2. Check for deadline (d) with executive sender (e) or explicit urgent request (f) - prioritize P1 if true
3. Check for executive sender (e) or urgent request (f) - prioritize P2 if true
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- Prioritize conditions in strict order (P0 > P1 > P2 > P3)
- Service failure (a) and business impact (b) are higher priority than deadline (d) or urgent request (f)
- Workaround availability (c) overrides deadline/urgency when present
- Executive sender (e) and urgent request (f) are secondary unless higher conditions fail

## Execution Checklist
- Check if (service failure AND business impact) OR no workaround is true → P0
- If false, check if (deadline AND executive sender) OR urgent request is true → P1
- If false, check if executive sender OR urgent request is true → P2
- If all false, default to P3

## Cautions
- Assumes email content accurately reflects service status and business impact
- May misclassify if email lacks clear indicators (e.g., ambiguous "follow usual schedule")
- Deadline presence requires explicit mention in email body
- Executive sender must have "executive" role in email metadata

Current observations and environment feedback always override this skill.