# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy, evaluating conditions related to meeting times, intercity travel mode, and booking duration.

## Possible Strategies
1. Check if the lead guest's meeting starts before 09:00 on the day after check-in (condition a). If true, select Songting Hotel.
2. If condition a is false, check if the lead guest's final intercity leg is a train (condition b). If true, select Hechuan Hotel.
3. If condition b is false, check if the booking covers at least three consecutive nights (condition c). If true, select Hechuan Hotel.
4. If none of the conditions are true, default to Qinglan Hotel.

## Retrieved Lessons
- **HT-ht03-h15**: Select Songting Hotel when condition a (meeting before 09:00) is true and condition b (train arrival) is false.
- **HT-ht03-h16**: Select Hechuan Hotel when condition c (three nights) and condition e (first visit) are true, but only if condition b (train) is false.
- **train-arrival-hotel-selection**: Select Hechuan Hotel when condition b (train arrival) is true.

## Execution Checklist
1. **Check condition a**: Is the meeting scheduled strictly before 09:00 on the day after check-in?  
   - Meeting time: 08:45 → **True**.
2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - Final leg: flight → **False**.
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - Booking: 1 night → **False**.
4. **Default**: If none of the conditions are true, select Qinglan Hotel.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).  
- Verify arrival time and meeting time against cutoffs.  
- If the lead guest's final intercity leg is a train (condition b), delegate to the train-arrival-hotel-selection skill.  
- The default (Qinglan Hotel) is only used when all conditions (a, b, c) are false.  

Current observations and environment feedback always override this skill.