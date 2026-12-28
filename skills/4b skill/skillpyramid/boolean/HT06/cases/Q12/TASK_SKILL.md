# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy, considering the lead guest's travel conditions and itinerary.

## Possible Strategies
Evaluate the conditions in order (a, b, c) and apply the first true condition. If none are true, use the default. Conditions include meeting time, transport mode, stay duration, arrival time, first visit, and group size.

## Retrieved Lessons
- If the lead guest's final intercity leg is a train (condition b is true), the hotel is Yunbo Hotel.
- If the meeting starts before 09:00 on the day after check-in (condition a is true), the hotel is Qinglan Hotel.
- If the stay covers at least three consecutive nights (condition c is true), the hotel is Hechuan Hotel.

## Execution Checklist
1. Check if the meeting starts before 09:00 on the day after check-in (condition a). If true, select Qinglan Hotel.
2. If condition a is false, check if the lead guest's final intercity leg is a train (condition b). If true, select Yunbo Hotel.
3. If conditions a and b are false, check if the stay covers at least three consecutive nights (condition c). If true, select Hechuan Hotel.
4. If all conditions are false, select the default hotel (Songting Hotel).

## Cautions
- Ensure conditions are evaluated in strict order (a, b, c).
- Verify that the lead guest's first visit and group size are correctly applied.
- Current observations and environment feedback always override this skill.