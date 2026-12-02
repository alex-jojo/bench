# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions and trip itinerary details.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If none are true, apply the default hotel selection. The lead guest's first visit (e) and arrival time (d) are considered, but only conditions a, b, c are prioritized.

## Retrieved Lessons
- **HT-ht12-h16-songting**: Songting Hotel is selected when condition a (meeting before 09:00) is true.
- **HT-ht12-h15**: Songting Hotel is selected when condition b (train intercity leg) is the first true condition.
- **HT-ht12-h19**: Songting Hotel is selected when condition c (three consecutive nights) is the first true condition.
- **HT-ht12-h14**: Qinglan Hotel is excluded when e (first visit), c (three nights), and d (arrival after 22:00) are true.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - **Result**: False (meeting starts at 09:30).
2. **Check condition b**: Lead guest's intercity leg is a train.  
   - **Result**: False (flight is used).
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - **Result**: False (stay is for one night).
4. **Default selection**: All conditions (a, b, c) are false.  
   - **Action**: Apply default hotel selection.  
   - **Note**: Since the lead guest is visiting for the first time (e = true), and none of the conditions a, b, c are met, the default is likely Qinglan Hotel (as it is not excluded by any condition in this scenario).

## Cautions
- Assumes condition priority order (a → b → c). 
- Default selection may vary based on undisclosed policy details.
- Ensure accurate interpretation of arrival times and intercity transport types.