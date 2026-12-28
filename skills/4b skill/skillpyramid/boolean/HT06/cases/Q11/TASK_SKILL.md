# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the lead guest's itinerary and company policy conditions.

## Possible Strategies
Evaluate the six facts (a-f) in order of priority to determine the first true condition, then select the corresponding hotel. If no conditions apply, use the default.

## Retrieved Lessons
- HT-ht06-h13: If the lead guest's final intercity leg is a train (b = true), the hotel is Yunbo Hotel.
- HT-ht06-h08: When a is true (meeting before 09:00) but the answer is incorrect, the correct hotel is Hechuan Hotel.
- HT-ht06-h02: If condition a (meeting before 09:00) is true, the hotel is Qinglan Hotel.

## Execution Checklist
1. **Check Condition a**: A meeting starts strictly before 09:00 on the morning after check-in. If true, select the hotel based on a.
2. **Check Condition b**: Use the lead guest's final intercity leg (train = true). If true, select Yunbo Hotel.
3. **Check Condition c**: Booking covers at least three nights. If true, use this condition.
4. **Check Condition d**: Arrival at or after 22:00. If true, select Hechuan Hotel.
5. **Check Condition e**: First visit to the city. If true, use this condition.
6. **Check Condition f**: At least two people. If true, use this condition.
7. **Default**: If all conditions are false, select the default hotel (Songting Hotel).

## Cautions
- Ensure conditions are evaluated in order of priority.
- Verify that all facts are correctly applied to the scenario.
- If condition a is true but the answer is incorrect, prioritize condition d or e.
- The default is used only if all three conditions are false.