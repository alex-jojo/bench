# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating specific conditions related to the trip itinerary.

## Possible Strategies
Evaluate the conditions in order (a, b, c) and select the first true condition. If none are true, use the default. The conditions are based on meeting times, transportation modes, stay duration, and arrival times.

## Retrieved Lessons
- If condition a (meeting starts before 09:00 on the day after check-in) is true, the hotel is Qinglan Hotel.
- If condition b (lead guest's final intercity leg is a train) is true, the hotel is determined based on the train arrival.
- If condition c (booking covers at least three consecutive nights) is true, the hotel is Hechuan Hotel.
- If none of the conditions are true, the default hotel is used.

## Execution Checklist
1. Check if the meeting starts before 09:00 on the day after check-in (condition a). If true, select Qinglan Hotel.
2. If condition a is false, check if the lead guest's final intercity leg is a train (condition b). If true, select the hotel based on the train arrival.
3. If conditions a and b are false, check if the booking covers at least three consecutive nights (condition c). If true, select Hechuan Hotel.
4. If all conditions are false, use the default hotel (Qinglan Hotel).

## Cautions
- Ensure the conditions are evaluated in order.
- Verify the arrival time and meeting time against the cutoffs.
- Confirm the number of guests and first-time visit status.
- Current observations and environment feedback always override this skill.