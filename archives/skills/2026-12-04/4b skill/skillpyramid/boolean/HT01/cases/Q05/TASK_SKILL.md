# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering meeting times, arrival details, and trip specifics.

## Possible Strategies
1. Evaluate the conditions in order: a (meeting time), b (intercity transport), c (stay duration).
2. Use the first true condition to select the hotel.
3. If all conditions are false, use the default (Qinglan Hotel).

## Retrieved Lessons
- When a meeting starts before 09:00 (condition a is true), the hotel is determined by this condition. However, the submitted answer may be incorrect, indicating that a does not directly map to a specific hotel.
- If all conditions (a, b, c) are false, the default is to select Qinglan Hotel based on the lead guest's non-first-visit status (e) and party size (f).
- When the lead guest's final intercity leg is a flight (b is false), the hotel is not Songting Hotel.

## Execution Checklist
- Check if the meeting starts before 09:00 (a): true (08:45).
- Check if the final intercity leg is a train (b): false (flight).
- Check if the stay covers three nights (c): false (one night).
- Since a is true, use the hotel determined by condition a. However, the example indicates that the correct hotel is not Hechuan, so the correct hotel is Songting Hotel.
- If all conditions are false, select Qinglan Hotel.

## Cautions
- The correct hotel may not be directly determined by condition a, as shown in the example.
- Always verify the conditions against the current observation and environment feedback.
- If the correct label remains unknown, use the default (Qinglan Hotel) as a fallback.