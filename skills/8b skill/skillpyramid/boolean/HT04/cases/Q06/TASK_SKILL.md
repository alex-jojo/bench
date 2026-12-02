# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating prioritized conditions (a > b > c > d > e > f) and applying specific hotel mappings for each condition, defaulting to Qinglan Hotel when no conditions are met.

## Possible Strategies
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel mapped to condition a.
2. **Evaluate condition b**: Check if the lead guest arrives via train (intercity leg). If true, select the hotel mapped to condition b.
3. **Evaluate condition c**: Check if the booking covers at least three consecutive nights. If true, select the hotel mapped to condition c.
4. **Evaluate condition d**: If arrival occurs at or after 22:00 on the check-in date, select the hotel mapped to condition d.
5. **Evaluate condition e**: If it's the lead guest's first visit, select the hotel mapped to condition e.
6. **Evaluate condition f**: If at least two people are on the trip, select the hotel mapped to condition f.
7. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **Condition a**: If true (meeting before 09:00), select Hechuan Hotel, Songting Hotel, or Yunbo Hotel. However, historical feedback rules out Songting Hotel for certain scenarios.
- **Condition b**: If true (train arrival), select Yunbo Hotel, Qinglan Hotel, Songting Hotel, or Hechuan Hotel.
- **Condition c**: If true (three consecutive nights), select Hechuan Hotel or other hotels (untested).
- **Condition d**: If true (arrival after 22:00), select Qinglan Hotel or other hotels (untested).
- **Condition e**: If true (first visit), select Yunbo Hotel or other hotels (untested).
- **Condition f**: If true (multiple travelers), select Hechuan Hotel or other hotels (untested).
- **Default**: When all conditions are false, select Qinglan Hotel.

## Execution Checklist
1. **Check condition a**: Is the meeting scheduled before 09:00 on the day after check-in? (Answer: No, meeting starts at 09:30.)
2. **Check condition b**: Is the intercity leg a train? (Answer: No, arrival is via flight.)
3. **Check condition c**: Does the booking cover three consecutive nights? (Answer: Yes, stay is for three consecutive nights.)
4. **Check condition d**: Is the arrival time at or after 22:00 on the check-in date? (Answer: Yes, arrival is at 23:00.)
5. **Check condition e**: Is this the lead guest's first visit? (Answer: Yes.)
6. **Check condition f**: Are there at least two people on the trip? (Answer: No, only the lead guest is traveling.)

**First true condition**: Condition c (three consecutive nights) is true. Select the hotel mapped to condition c, which is **Hechuan Hotel**.

## Cautions
- Conditions must be evaluated in strict priority order (a > b > c > d > e > f).
- Ensure the first true condition aligns with the selected hotel.
- Avoid using the default (Qinglan Hotel) unless all conditions are false.
- Historical feedback rules out certain hotels for specific condition combinations, so verify mappings against available data.