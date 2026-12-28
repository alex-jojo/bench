# Hotel Selection Based on Train Arrival and Meeting Time

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's intercity travel mode (train) and meeting time relative to check-in.

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition b). If true, Songting Hotel is selected.
2. If condition b is false, evaluate condition a (meeting time < 09:00 on day after check-in). If true, Songting Hotel is selected.
3. If neither condition a nor b is true, evaluate other conditions (c, d, e, f) in order. If none are true, default to Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h06: Train arrival (condition b true) → Songting Hotel.
- HT-ht07-h11: Meeting time < 09:00 (condition a true) → Songting Hotel.
- HT-ht07-h13: Meeting time < 09:00 (condition a true) → Songting Hotel.

## Execution Checklist
1. Check if the lead guest's final intercity leg is a train (condition b). 
   - If true: Select Songting Hotel.
2. If condition b is false, check if the meeting starts before 09:00 on the day after check-in (condition a). 
   - If true: Select Songting Hotel.
3. If neither condition a nor b is true, evaluate conditions c (three-night stay), d (arrival after 22:00), e (first visit), and f (group size) in order.
   - Use the first true condition's hotel selection.
4. If all conditions are false, default to Qinglan Hotel.

## Cautions
- Ensure the lead guest's arrival mode is a train and meeting time is after 09:00 to avoid conflicting conditions.
- Verify the stay duration (condition c) and arrival time (condition d) if conditions a or b are false.
- Confirm the lead guest's first visit (condition e) and group size (condition f) if needed.