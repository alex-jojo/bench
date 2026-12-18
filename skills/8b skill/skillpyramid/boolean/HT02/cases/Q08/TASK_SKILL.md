# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a (meeting time), b (arrival method), and c (stay duration) in order. Uses the first true condition's mapped hotel. If all conditions are false, applies the default logic.

## Possible Strategies
1. Evaluate condition a: Check if the meeting starts strictly before 09:00 on the check-in day.
2. Evaluate condition b: Determine if the lead guest arrived via train.
3. Evaluate condition c: Verify if the booking covers three consecutive nights.
4. If all conditions are false, apply default logic based on first-time visit and group size.

## Retrieved Lessons
- **hotel-selection-based-on-condition-evaluation**: Prioritizes conditions a → b → c → default.
- **HT-ht02-h15**: Selects Hechuan Hotel for first-time group visits (e = true, f = true).
- **HT-ht02-h14**: Selects Hechuan Hotel for train arrivals (b = true).
- **HT-ht02-h03**: Selects Hechuan Hotel for three consecutive nights (c = true).

## Execution Checklist
- **Check condition a**: The meeting starts at 09:10, which is after 09:00 → **false**.
- **Check condition b**: The lead guest arrives by car → **false**.
- **Check condition c**: The trip is for 2 nights → **false**.
- **Default logic**: Since all conditions are false, evaluate first-time visit (e = true) and group size (f = false). The default applies when all conditions fail, but group size (f) is false. Based on retrieved skills, the default may still map to **Hechuan Hotel** for first-time visits, even if f = false.

## Cautions
- Ensure conditions are evaluated in order (a → b → c → default).
- Default logic may depend on unlisted factors like first-time visits.
- Avoid assumptions about unmentioned conditions.

Current observations and environment feedback always override this skill.