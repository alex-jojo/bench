# Hotel Selection Based on Arrival and Transport

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the lead guest's arrival method, arrival time, and trip details, prioritizing conditions that trigger specific hotel selections.

## Possible Strategies
Evaluate conditions in priority order (a, b, d, c) to determine the hotel. If no condition is met, use the default. Special cases like train arrivals after 22:00 override general rules.

## Retrieved Lessons
- **train-arrival-late-check-in**: When the lead guest arrives by train and the arrival time is after 22:00, the hotel is Yunbo Hotel.
- **HT-ht11-h07**: When the lead guest arrives by train (condition b) and the arrival time is after 22:00 (condition d), the hotel is Yunbo Hotel.
- **HT-ht11-h11**: Delegate hotel selection to the condition-priority-based hotel selector when the lead guest arrives by train and the arrival time is after 22:00.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - The meeting is at 14:00, which is after 09:00 → **false**.

2. **Check condition b**: Lead guest arrives by train (high-speed or conventional).  
   - The lead guest's route is a high-speed train → **true**.

3. **Check condition d**: Arrival time is at or after 22:00 on the check-in date.  
   - Hotel arrival is at 00:20 the day after check-in → **true**.

4. **Check condition c**: Booking covers at least three consecutive nights.  
   - The trip covers one night → **false**.

5. **Apply specialized rule for train arrival after 22:00**:  
   - Since condition b (train arrival) and condition d (arrival after 22:00) are both true, use the **train-arrival-late-check-in** skill.  
   - This skill specifies that the hotel is **Yunbo Hotel** when both conditions are met.

## Cautions
- Ensure arrival time and transport type are correctly interpreted.  
- Prioritize train arrivals after 22:00 over other conditions.  
- If the lead guest's arrival method or time changes, re-evaluate conditions and adjust the hotel selection accordingly.  

Current observations and environment feedback always override this skill.