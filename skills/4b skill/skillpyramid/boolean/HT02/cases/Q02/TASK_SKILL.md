# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, evaluating conditions in order.

## Possible Strategies
1. **Check Condition a**: If the meeting starts before 09:00 on the day after check-in, select Qinglan Hotel.
2. **Check Condition b**: If the lead guest arrives by train (not coach, flight, or car), select Hechuan Hotel.
3. **Check Condition c**: If the booking covers at least three consecutive nights, select the hotel based on this condition.
4. **Check Condition d**: If arrival is at or after 22:00 on the check-in date, select the hotel based on this condition.

## Retrieved Lessons
- **Condition a (meeting time)**: When true, select Qinglan Hotel.
- **Condition b (train arrival)**: When true, select Hechuan Hotel.
- **Condition c (three nights)**: When true, select the hotel based on this condition.
- **Condition d (arrival time)**: When true, select the hotel based on this condition.

## Execution Checklist
1. **Check Condition a**: Is the meeting strictly before 09:00 on the morning after check-in? If true, select Qinglan Hotel.
2. **Check Condition b**: Is the lead guest arriving by train (not coach, flight, or car)? If true, select Hechuan Hotel.
3. **Check Condition c**: Does the booking cover at least three consecutive nights? If true, select the hotel based on this condition.
4. **Check Condition d**: Is the hotel arrival at or after 22:00 on the check-in date? If all previous conditions are false, select the hotel based on this condition.

## Cautions
- Ensure conditions are evaluated in order. Use the default only if all three conditions (a, b, c) are false.
- All four hotels are available and within budget. The correct hotel is determined by the first true condition.
Current observations and environment feedback always override this skill.