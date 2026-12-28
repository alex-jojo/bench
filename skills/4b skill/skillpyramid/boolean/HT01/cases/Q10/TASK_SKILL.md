# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's trip details and company policy conditions.

## Possible Strategies
Evaluate the six conditions (a to f) in order of priority. The first true condition determines the hotel. If none are true, use the default. Conditions include:
- a: Meeting before 09:00 on the day after check-in
- b: Final intercity leg is a train
- c: At least three consecutive nights
- d: Arrival after 22:00 on check-in date
- e: First visit to destination
- f: At least two people on trip

## Retrieved Lessons
- **Condition b (train arrival)**: Select Yunbo Hotel when the lead guest's final intercity leg is a train.
- **Condition c (three nights)**: Select Hechuan Hotel if the booking covers at least three consecutive nights.
- **Condition d (arrival time)**: Select Songting Hotel if arrival is at or after 22:00 on check-in date.
- **Condition e (first visit)**: May influence the selection but is overridden by earlier conditions.
- **Condition f (trip size)**: Not applicable here as the lead guest is alone.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in?  
   - **False** (meeting at 09:10).
2. **Check condition b**: Final intercity leg is a train?  
   - **True** (arrive by train).
   - **Select Yunbo Hotel** (per retrieved skill).
3. **Check condition c**: At least three consecutive nights?  
   - **True** (5 nights), but condition b is already true.
4. **Check condition d**: Arrival after 22:00 on check-in date?  
   - **False** (arrive at 21:15).
5. **Check condition e**: First visit to destination?  
   - **True**, but overridden by condition b.
6. **Check condition f**: At least two people on trip?  
   - **False** (lead guest alone).

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).  
- Ensure arrival time and transport type match the itinerary.  
- Verify trip size and first-visit status for accuracy.  
- If condition b is true, it takes precedence over other conditions.  
- The default (if all conditions are false) is not applicable here.  

Current observations and environment feedback always override this skill.