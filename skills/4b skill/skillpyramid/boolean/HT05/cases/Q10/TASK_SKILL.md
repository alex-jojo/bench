# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the company's travel policy to select the correct hotel based on arrival time, transport type, stay duration, and visit status.

## Possible Strategies
1. Check if condition `a` (meeting before 09:00) is true. If true, determine the hotel based on first visit status (e) and intercity transport type (b).
2. If `a` is false, check if condition `b` (train arrival) is true. If true, select the hotel based on train arrival and first visit status.
3. If `b` is false, check if condition `c` (three nights) is true. If true, select the hotel based on first visit and arrival timing.
4. If all conditions are false, use the default hotel.

## Retrieved Lessons
- **HT-ht05-h12**: When the lead guest's route is a high-speed train (b is true), the required hotel is **Yunbo Hotel**.
- **HT-ht05-h01**: If the lead guest's route is a train (b is true) and they are visiting for the first time (e is true), the hotel is **Yunbo Hotel**.
- **HT-ht05-h13**: When the lead guest's final intercity leg is a train (b is true) and the stay is for three nights (c is true), the hotel is **Qinglan Hotel**. However, in this case, the stay is only one night, so this does not apply.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - Meeting is at 14:00 (after 09:00), so **a is false**.
2. **Check condition b**: Lead guest's final intercity leg is a train.  
   - Route is a high-speed train, so **b is true**.
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - Trip is for one night, so **c is false**.
4. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - Arrival is at 20:40, so **d is false**.

Since **b is true**, the hotel is determined by the train arrival and first visit status.

## Cautions
- Prioritize condition order strictly. Confirm arrival time and transport type match the scenario.
- If the stay duration (c) or arrival timing (d) changes, re-evaluate conditions.
- The default hotel is only used when all conditions are false, which is not the case here.

Current observations and environment feedback always override this skill.