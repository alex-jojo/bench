# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic for business trip itineraries.

## Possible Strategies
1. **Evaluate conditions in priority order**: Check if the first meeting starts before 09:00 (condition a), then check train arrival (condition b), then check for three consecutive nights (condition c).
2. **Apply condition-specific mappings**:
   - If condition **a** is true (meeting before 09:00), select **Hechuan Hotel**.
   - If condition **b** is true (train arrival) and **a** is false, select **Hechuan Hotel**.
   - If condition **c** is true (three consecutive nights) and **a**/**b** are false, select **Hechuan Hotel**.
3. **Default logic**:
   - If arrival time ≥22:00 (condition d), select **Songting Hotel**.
   - If first visit (condition e) is true, select **Hechuan Hotel**.
   - If group size ≥2 (condition f), select **Yunbo Hotel**.
   - Default: select **Qinglan Hotel**.

## Retrieved Lessons
- **condition-to-hotel-mapper**: Prioritizes conditions a → b → c, with train arrival (b) and early meetings (a) favoring Hechuan Hotel. Default logic handles edge cases like arrival time, first visits, and group size.

## Execution Checklist
- **Check meeting time**: Is the first meeting strictly before 09:00 on the day after check-in? (Yes: 08:20 → **a = true**)
- **Check arrival method**: Is the lead guest arriving by train? (Yes → **b = true**)
- **Check stay duration**: Are three consecutive nights booked? (No: 2 nights → **c = false**)
- **Check arrival time**: Is arrival ≥22:00? (No: 23:10 → **d = true**, but overridden by earlier conditions)
- **Check first visit**: Has the lead guest visited before? (Yes → **e = false**)
- **Check group size**: Are at least two people on the trip? (Yes → **f = true**)

## Cautions
- Conditions are evaluated in strict priority order (a → b → c). Even if multiple conditions are true, the first one determines the selection.
- Arrival time (d) and group size (f) only influence the default logic if all priority conditions (a-c) are false.
- Ensure accurate interpretation of "consecutive nights" and "first visit" status.

Current observations and environment feedback always override this skill.