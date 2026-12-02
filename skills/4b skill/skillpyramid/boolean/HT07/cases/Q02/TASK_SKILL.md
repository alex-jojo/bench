# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to meeting time, transportation type, and stay duration.

## Possible Strategies
1. Check if the meeting starts before 09:00 on the morning after check-in (condition a).
2. Determine if the final intercity leg is a train (condition b).
3. Verify if the booking covers at least three consecutive nights (condition c).
4. Use the default if none of the above conditions are met.

## Retrieved Lessons
- If the meeting starts before 09:00 (condition a), the hotel is Songting Hotel.
- If the final intercity leg is a train (condition b) and arrival is at or after 22:00 (condition d), the hotel is Hechuan Hotel.
- If the final intercity leg is a train (condition b), the hotel is Hechuan Hotel.
- If the meeting starts before 09:00 (condition a), the hotel is Hechuan Hotel.

## Execution Checklist
- Check if the meeting starts before 09:00 on the morning after check-in. If true, select Songting Hotel.
- Check if the final intercity leg is a train. If true, check if arrival is at or after 22:00. If true, select Hechuan Hotel.
- Check if the booking covers at least three consecutive nights. If true, select Hechuan Hotel.
- If none of the above conditions are met, select the default hotel.

## Cautions
- Ambiguities in condition definitions may require re-evaluation of facts.
- Ensure all conditions are checked in the specified order.
- The default hotel selection should be used only if all conditions are false.