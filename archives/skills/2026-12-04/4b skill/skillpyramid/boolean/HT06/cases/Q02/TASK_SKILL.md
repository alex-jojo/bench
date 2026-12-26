# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering the lead guest's itinerary, arrival time, meeting schedule, and other relevant conditions.

## Possible Strategies
1. Evaluate the conditions a, b, c, and d in order to determine which applies.
2. If a condition is met, select the corresponding hotel.
3. If none of the conditions are met, use the default hotel.

## Retrieved Lessons
- When the lead guest's intercity leg is a train (condition b is true), the required hotel is Yunbo Hotel.
- If the meeting starts before 09:00 on the morning after check-in (condition a is true), the hotel is determined by condition a.
- If the stay covers at least three consecutive nights (condition c is true), the hotel is determined by condition c.
- If the arrival time is at or after 22:00 on the check-in date (condition d is true), the hotel is determined by condition d.

## Execution Checklist
1. Check if the meeting starts before 09:00 on the morning after check-in (condition a). If true, select the hotel based on condition a.
2. If condition a is false, check if the lead guest's intercity leg is a train (condition b). If true, select Yunbo Hotel.
3. If condition b is false, check if the stay covers at least three consecutive nights (condition c). If true, select the hotel based on condition c.
4. If condition c is false, check if the arrival time is at or after 22:00 on the check-in date (condition d). If true, select the hotel based on condition d.
5. If none of the conditions are true, use the default hotel.

## Cautions
- Ensure that the conditions are evaluated in the correct order (a, b, c, d).
- Verify that the arrival time and meeting schedule are correctly interpreted according to the local time.
- The default hotel is used only when all conditions are false.
Current observations and environment feedback always override this skill.