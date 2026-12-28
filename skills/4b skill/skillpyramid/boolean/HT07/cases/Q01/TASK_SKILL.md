# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the lead guest's travel policy, meeting time, and arrival details.

## Possible Strategies
1. Check if the meeting starts before 09:00 on the morning after check-in (condition a).
2. If a is false, check if the final intercity leg is a train (condition b).
3. If b is false, check if the booking covers at least three consecutive nights (condition c).
4. If none of the above, use the default hotel.

## Retrieved Lessons
- HT-ht07-h11: Use intercity mode (train) to determine hotel.
- HT-ht07-h06: Train arrival triggers specific hotel selection.
- HT-ht07-h13: Meeting time relative to check-in determines hotel.
- HT-ht07-h07: First visit to city triggers specific hotel selection.

## Execution Checklist
1. Check if meeting starts before 09:00 (condition a):
   - If true, select hotel based on condition a (Songting Hotel).
   - If false, check if final intercity leg is a train (condition b).
2. Check if final intercity leg is a train (condition b):
   - If true, select hotel based on condition b (Songting Hotel).
   - If false, check if booking covers three consecutive nights (condition c).
3. Check if booking covers three consecutive nights (condition c):
   - If true, select hotel based on condition c (Hechuan Hotel).
   - If false, use default hotel (Qinglan Hotel).

## Cautions
- Always evaluate conditions in order (a → b → c).
- Ensure arrival time is after 22:00 (condition d) if relevant.
- Verify that the lead guest's first visit (condition e) is considered if applicable.
- Confirm at least two people are on the trip (condition f) if required.
Current observations and environment feedback always override this skill.