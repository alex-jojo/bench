# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel by evaluating conditions in order (a, b, c, d, e, f), with specific rules for each condition and a default fallback.

## Possible Strategies
1. **Condition a**: Check if the meeting starts before 09:00 on the morning after check-in. If true, select Qinglan Hotel.
2. **Condition b**: Check if the lead guest arrives by train. If true, select Yunbo Hotel (overrides a).
3. **Condition c**: Check if the booking covers at least three consecutive nights. If true, select Hechuan Hotel (overrides a and b if applicable).
4. **Condition d**: Check if the hotel arrival is at or after 22:00 on the check-in date. If true, select Songting Hotel.
5. **Condition e**: Check if this is the lead guest's first visit. If true, apply specific rules (e.g., prioritize train arrivals).
6. **Condition f**: Check if at least two people are on the trip. If true, apply specific rules (e.g., prioritize train arrivals).

## Retrieved Lessons
- **Condition a**: When true, select Qinglan Hotel (HT-ht01-h03).
- **Condition b**: When true (train arrival), select Yunbo Hotel (hotel-selection-train-arrival).
- **Condition c**: When true (3 nights) and condition b is false, select Hechuan Hotel (HT-ht01-h20).
- **Condition d**: When true (arrival after 22:00), select Songting Hotel (HT-ht01-h04).
- **Condition e**: When true (first visit), prioritize train arrivals if applicable.
- **Condition f**: When true (multiple travelers), prioritize train arrivals if applicable.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - **True**: Select Qinglan Hotel.  
   - **False**: Proceed to Condition b.  
2. **Check Condition b**: Final intercity leg is a train.  
   - **True**: Select Yunbo Hotel (overrides a).  
   - **False**: Proceed to Condition c.  
3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - **True**: Select Hechuan Hotel (overrides a and b if applicable).  
   - **False**: Proceed to Condition d.  
4. **Check Condition d**: Hotel arrival is at or after 22:00 on the check-in date.  
   - **True**: Select Songting Hotel.  
   - **False**: Proceed to Condition e.  
5. **Check Condition e**: First visit to destination.  
   - **True**: Apply rules for first-time visitors (e.g., prioritize train arrivals).  
   - **False**: Proceed to Condition f.  
6. **Check Condition f**: At least two people on the trip.  
   - **True**: Apply rules for multi-traveler scenarios (e.g., prioritize train arrivals).  
   - **False**: Use the default hotel.

## Cautions
- **Condition Order**: Always evaluate conditions in the order a → b → c → d → e → f.  
- **Condition Precedence**: If condition b (train arrival) is true, it overrides a, c, d, e, f.  
- **First True Condition**: Use the hotel corresponding to the first true condition in the sequence.  
- **Default**: If all conditions are false, select the default hotel (not explicitly listed in the task, but per the framework).  
- **Conflict Resolution**: If multiple conditions are true, the first one in the sequence takes priority.  
- **Environment Feedback**: Current observations and feedback always override this skill.