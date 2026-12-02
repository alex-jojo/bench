# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating prioritized conditions (a > b > c > d > e > f) and applying specific hotel mappings for each condition, defaulting to Qinglan Hotel when no conditions are met.

## Possible Strategies
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel mapped to condition a.
2. **Evaluate condition b**: Determine the intercity transport type. If the lead guest arrives via train, select the hotel mapped to condition b.
3. **Evaluate condition c**: Verify if the stay covers at least three consecutive nights. If true, select the hotel mapped to condition c.
4. **Evaluate condition d**: Compare arrival time with 22:00 on the check-in date. If arrival is at or after 22:00, select the hotel mapped to condition d.
5. **Evaluate condition e**: Check if it's the lead guest's first visit. If true, select the hotel mapped to condition e.
6. **Evaluate condition f**: Confirm if at least two people are on the trip. If true, select the hotel mapped to condition f.
7. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: False in this scenario (meeting at 09:30).
- **Condition b (train arrival)**: False (arrival via flight).
- **Condition c (three consecutive nights)**: True (stay is for 3 nights).
- **Condition d (arrival after 22:00)**: False (arrival at 19:30).
- **Condition e (first visit)**: True (lead guest's first visit), but overridden by condition c.
- **Condition f (multiple travelers)**: False (only the lead guest is traveling).

## Execution Checklist
1. **Check meeting time (condition a)**: Meeting starts at 09:30 → **False**.
2. **Check intercity transport (condition b)**: Arrival via flight → **False**.
3. **Check stay duration (condition c)**: 3 consecutive nights → **True**. Select hotel mapped to condition c.
4. **Check arrival time (condition d)**: Arrival at 19:30 → **False**.
5. **Check first visit (condition e)**: True, but overridden by condition c.
6. **Check number of travelers (condition f)**: False.

## Cautions
- **Condition c mapping**: The hotel for condition c (three consecutive nights) is mapped to **Hechuan Hotel** based on historical data, but this mapping may require further validation.
- **Default selection**: Only applicable if all conditions (a, b, c) are false. In this case, condition c is true, so the default (Qinglan Hotel) is not used.
- **Priority order**: Conditions must be evaluated in strict order (a > b > c > d > e > f). Overriding conditions are not allowed unless explicitly stated.

Current observations and environment feedback always override this skill.