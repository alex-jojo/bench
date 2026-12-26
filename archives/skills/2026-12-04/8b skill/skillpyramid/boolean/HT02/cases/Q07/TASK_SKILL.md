# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic for business trip itineraries.

## Possible Strategies
1. **Evaluate Condition a**: Check if the first meeting starts strictly before 09:00 on the day after check-in. If true, select **Hechuan Hotel**.
2. **Evaluate Condition b**: Verify if the lead guest arrived via train (not coach/car/flight). If true, select **Hechuan Hotel**.
3. **Evaluate Condition c**: Confirm the booking covers at least three consecutive nights. If true, select **Hechuan Hotel**.
4. **Default Logic**: If all a-c are false:
   - Check arrival time (d): If ≥22:00, select **Songting Hotel**.
   - If first visit (e), select **Hechuan Hotel**.
   - If group size ≥2 (f), select **Yunbo Hotel**.
   - Default: Select **Qinglan Hotel**.

## Retrieved Lessons
- **condition-to-hotel-mapper**: Conditions are prioritized (a → b → c), and hotels are selected based on the first true condition. Default logic handles remaining scenarios using arrival time, first visit status, and group size.

## Execution Checklist
- **Check meeting time**: Is the first meeting strictly before 09:00 on the day after check-in? (Yes → Hechuan Hotel)
- **Check arrival method**: Is the lead guest's intercity leg a train? (Coach → Skip to next condition)
- **Check stay duration**: Are three consecutive nights booked? (Yes → Hechuan Hotel)
- **Default checks**:
  - Arrival time: 21:59 (before 22:00 → Skip)
  - First visit: Yes (Lead guest's first visit → Hechuan Hotel)
  - Group size: 2 people → Yunbo Hotel (but overridden by earlier conditions)

## Cautions
- Conditions are evaluated in strict priority order. Earlier conditions override later ones.
- Arrival time (d) and group size (f) only influence the default logic if a-c are false.
- Ensure accurate timing data for condition a and d (e.g., 08:59 vs 09:00, 21:59 vs 22:00).

Current observations and environment feedback always override this skill.