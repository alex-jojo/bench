# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a, b, and c in sequence, then using the default if all are false.

## Possible Strategies
1. **Check Condition a**: Determine if the meeting starts strictly before 09:00 on the day after check-in. In this case, the meeting is at 14:00, so **a is false**.
2. **Check Condition b**: Verify if the lead guest's intercity leg is a train (b = true). The lead guest arrived by flight, so **b is false**.
3. **Check Condition c**: Confirm if the booking covers at least three consecutive nights. The trip covers one night, so **c is false**.
4. **Default**: Since all conditions a, b, and c are false, use the default policy.

## Retrieved Lessons
- **Condition a priority rules**: When a is true, Yunbo > Qinglan > Songting (Hechuan excluded).
- **Train arrival prioritization (HT-ht10-h20)**: Songting is selected when b = true and evaluated first.
- **First visit/party size considerations (HT-ht10-h07)**: Qinglan is selected when e and f are true, but e is false here.
- **Condition-a-priority-rules**: Excludes Hechuan when a is true, but a is false here.

## Execution Checklist
- **Verify meeting time**: 14:00 is after 09:00 → **a = false**.
- **Confirm intercity transport**: Flight → **b = false**.
- **Check booking duration**: One night → **c = false**.
- **Default selection**: No conditions apply, so use default policy (Hechuan Hotel).

## Cautions
- Ensure accurate interpretation of local arrival times (20:40 is before 22:00 → **d = false**).
- Verify transport modes and booking duration calculations.
- The default policy may vary based on company-specific rules not explicitly stated here.

Current observations and environment feedback always override this skill.