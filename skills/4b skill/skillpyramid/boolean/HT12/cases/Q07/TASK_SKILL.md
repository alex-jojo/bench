# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival time, meeting schedule, and trip details.

## Possible Strategies
Evaluate the six conditions (a-f) in order of priority. The first true condition determines the hotel selection. If no conditions are true, use the default hotel.

## Retrieved Lessons
- HT-ht12-h19: Select Songting Hotel if conditions d (arrival after 22:00) and c (three-night stay) are true, and f (at least two people) is false.
- HT-ht12-h09: Select Hechuan Hotel if condition e (first visit) is true.
- HT-ht12-h15: Select Songting Hotel if condition b (train arrival) is true.
- HT-ht12-h12: Select Songting Hotel if condition a (meeting before 09:00) is true.
- HT-ht12-h01: Select Songting Hotel if condition a is true.
- HT-ht12-h10: Use the default hotel (Qinglan Hotel) if no conditions are met.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - **False** (meeting starts at 09:10).
2. **Check Condition b**: Lead guest arrives by train.  
   - **False** (arrives by car).
3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - **False** (2 consecutive nights).
4. **Check Condition d**: Arrival at or after 22:00 on check-in date.  
   - **True** (arrives at 23:10).
5. **Check Condition e**: First visit to the destination city.  
   - **True** (lead guest is visiting for the first time).
6. **Check Condition f**: At least two people on the trip.  
   - **False** (lead guest is alone).

**First True Condition**: Condition d (arrival after 22:00) is true.  
**Hotel Selection**: Songting Hotel (based on ConditionEvaluator logic for d).

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c → d → e → f).  
- Verify arrival time and meeting schedule against the specified cutoffs.  
- Confirm that the default hotel is used only when all conditions are false.  
- If condition d is true but c is false, follow the logic from HT-ht12-h19 (Songting Hotel) as per the priority of d being the first true condition.