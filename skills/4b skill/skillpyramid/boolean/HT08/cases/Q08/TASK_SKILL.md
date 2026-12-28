# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a, b, c, d) in order. If none are true, use the default (Qinglan Hotel).

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d.
2. If condition a (meeting before 09:00) is true, select Hechuan Hotel.
3. If condition b (train arrival) is true, select Yunbo Hotel.
4. If condition c (three consecutive nights) is true, select Songting Hotel.
5. If condition d (arrival after 22:00) is true, select Qinglan Hotel.
6. If none of the above conditions are true, use the default (Qinglan Hotel).

## Retrieved Lessons
- **HT-ht08-h19**: Select Hechuan Hotel when condition a (meeting before 09:00) and e (first visit) are true.
- **hotel-selection-condition-priority**: Prioritize condition b (train arrival) over other conditions.
- **HT-ht08-h20**: Use condition d (arrival after 22:00) when applicable.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - The first meeting is at 08:20, so condition a is true.  
   - **Select Hechuan Hotel**.
2. **Check condition b**: Final intercity leg is by train.  
   - The lead guest arrives by train, so condition b is true.  
   - However, condition a is already true, so it takes precedence.
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - The lead guest is staying for 5 nights, so condition c is true.  
   - Still, condition a is the first true condition.
4. **Check condition d**: Arrival is at or after 22:00.  
   - The lead guest arrives at 23:10, so condition d is true.  
   - Again, condition a is the first true condition.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c → d).  
- If the lead guest is traveling alone, condition f (at least two people) is false, but this does not affect the hotel selection in this scenario.  
- Always verify the arrival time and meeting time against the cutoffs specified in the conditions.  
- If all conditions are false, the default (Qinglan Hotel) is selected.  
- The lead guest's first visit (condition e) and train arrival (condition b) are relevant but secondary to condition a in this case.