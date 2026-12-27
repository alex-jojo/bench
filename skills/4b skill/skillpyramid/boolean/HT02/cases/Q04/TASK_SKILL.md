# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering meeting time, transportation mode, stay duration, and arrival time.

## Possible Strategies
1. Check if the meeting starts before 09:00 on the morning after check-in (condition a). If true, select the hotel based on this condition.
2. If condition a is false, check if the lead guest's final intercity leg is a train (condition b). If true, select the hotel based on this condition.
3. If conditions a and b are false, check if the stay covers at least three consecutive nights (condition c). If true, select the hotel based on this condition.
4. If all previous conditions are false, use the default (condition d) which is based on arrival time after 22:00.

## Retrieved Lessons
- **Condition a (meeting time):** If the meeting starts before 09:00 on the day after check-in, the hotel is Qinglan Hotel.
- **Condition b (transportation mode):** If the lead guest arrives by train, the hotel is Hechuan Hotel.
- **Condition c (stay duration):** If the stay is for at least three consecutive nights, the hotel is selected based on this condition.
- **Condition d (arrival time):** If the arrival is at or after 22:00, the hotel is selected based on this condition.

## Execution Checklist
1. **Check meeting time (a):** If the meeting starts before 09:00 on the morning after check-in, select Qinglan Hotel.
2. **Check transportation mode (b):** If the lead guest arrives by train, select Hechuan Hotel.
3. **Check stay duration (c):** If the stay is for at least three consecutive nights, select the hotel based on this condition.
4. **Check arrival time (d):** If arrival is at or after 22:00, select the hotel based on this condition.
5. **Default:** If none of the above conditions are met, select the default hotel based on the remaining criteria.

## Cautions
- Ensure conditions are evaluated in the correct order (a, b, c, d).
- Verify that all facts (meeting time, transportation mode, stay duration, arrival time) are applied as per the problem's constraints.
- Current observations and environment feedback always override this skill.