# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate company travel policy conditions to select the appropriate contract hotel from four available options.

## Possible Strategies
Evaluate conditions in the specified order (a > c > d > e > b > f) and select the hotel associated with the first true condition. If all conditions fail, use the default hotel.

## Retrieved Lessons
- hotel-selection-condition-evaluator: Conditions must be evaluated in strict priority order (a > c > d > e > b > f).
- HT-ht05-h12: If all conditions a, c, d, e are false but b and f are true, use the default hotel (Yunbo Hotel).
- HT-ht05-h08: If b (train) and c (three+ nights) are true, select Yunbo Hotel.

## Execution Checklist
1. **Check Condition a**: Is the first meeting strictly before 09:00 on the morning after check-in?  
   - In this case: **True** (meeting at 08:20).
2. **If a is false, check Condition c**: Does the booking cover at least three consecutive nights?  
   - In this case: **True** (5 nights).
3. **If c is false, check Condition d**: Is arrival at or after 22:00 on check-in date?  
   - In this case: **True** (arrival at 23:10).
4. **If d is false, check Condition e**: Is this the lead guest's first visit?  
   - In this case: **False** (visited before).
5. **If e is false, check Condition b**: Is the final intercity leg a train?  
   - In this case: **True** (intercity train).
6. **If b is false, check Condition f**: Are at least two people on the trip?  
   - In this case: **True** (lead guest + colleague).

## Cautions
- Conditions must be evaluated in strict order: a > c > d > e > b > f.
- The default hotel (Yunbo Hotel) is only used if all conditions a-d are false.
- "First visit" status must be explicitly stated in the trip details.
- Arrival time comparisons must use local time zone (22:00 on check-in date).

Current observations and environment feedback always override this skill.