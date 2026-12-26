# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating prioritized conditions (a > b > c > d > e > f) and applying specific hotel mappings, defaulting to Qinglan Hotel when no conditions are met.

## Possible Strategies
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in (e.g., 08:30). If true, select the hotel mapped to condition a.
2. **Evaluate condition b**: Confirm if the lead guest arrives via train (intercity leg). If true, select the hotel mapped to condition b.
3. **Evaluate condition c**: Check if the booking covers at least three consecutive nights. If true, select the hotel mapped to condition c.
4. **Evaluate condition d**: Compare arrival time with 22:00 on the check-in date. If true, select the hotel mapped to condition d.
5. **Evaluate condition e**: Confirm if it's the lead guest's first visit. If true, select the hotel mapped to condition e.
6. **Evaluate condition f**: Check if at least two people are on the trip. If true, select the hotel mapped to condition f.
7. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **Condition a**: When true (meeting before 09:00), the hotel is not Songting Hotel (as per historical feedback). Possible options: Yunbo Hotel or Hechuan Hotel.
- **Condition b**: When true (train arrival), the hotel could be Yunbo Hotel, Qinglan Hotel, Songting Hotel, or Hechuan Hotel.
- **Condition c**: When true (three consecutive nights), the hotel is Hechuan Hotel (H01, H18) or other options (untested).
- **Condition d**: When true (arrival after 22:00), the hotel is Qinglan Hotel (H02, H17) or other options (untested).
- **Condition e**: When true (first visit), the hotel is Yunbo Hotel (H01, H16) or other options (untested).
- **Condition f**: When true (multiple travelers), the hotel is Hechuan Hotel (H01, H18) or other options (untested).
- **Default**: When a, b, c are false, the default is Qinglan Hotel (H02, H17).

## Execution Checklist
1. **Check meeting time**: Confirm the meeting starts strictly before 09:00 (e.g., 08:30). If true, proceed to condition a.
2. **Check intercity transport**: Confirm the lead guest arrives via train. If true, proceed to condition b.
3. **Check stay duration**: Confirm the booking covers at least three consecutive nights. If true, proceed to condition c.
4. **Check arrival time**: Compare arrival time with 22:00 on the check-in date. If true, proceed to condition d.
5. **Check first visit**: Confirm it's the lead guest's first visit. If true, proceed to condition e.
6. **Check group size**: Confirm at least two people are on the trip. If true, proceed to condition f.
7. **Default**: If all conditions are false, select Qinglan Hotel.

## Cautions
- **Condition a mapping**: Historical feedback rules out Hechuan Hotel for condition a. The correct hotel for condition a might be Yunbo Hotel or Songting Hotel.
- **Condition b mapping**: Train arrival (condition b) could map to multiple hotels, but the exact mapping is unresolved.
- **Condition d mapping**: Arrival after 22:00 (condition d) might map to Qinglan Hotel, but this is unconfirmed.
- **Default reliance**: The default (Qinglan Hotel) is only used when a, b, and c are false. Ensure conditions are evaluated in order.
- **Feedback dependency**: Historical feedback confirms specific hotels are ruled out for certain condition combinations, reinforcing the need for prioritized evaluation.

Current observations and environment feedback always override this skill.