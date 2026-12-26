# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the first true condition from a, b, c, or the default (d).

## Possible Strategies
1. Check condition a (meeting before 09:00 on the morning after check-in). If true, select Hechuan Hotel.
2. If a is false, check condition b (train arrival). If true, evaluate condition d (arrival after 22:00). If d is true, select Yunbo Hotel.
3. If b is true but d is false, check condition c (three+ nights). If true, select Qinglan Hotel.
4. If all conditions are false, use the default (d) and select Songting Hotel.

## Retrieved Lessons
- **HT-ht11-h15**: When condition a is false, check conditions b and d. If both are true, use the hotel-selection-based-on-condition-priority skill.
- **HT-ht11-h07**: When condition b and d are true, select Yunbo Hotel.
- **HT-ht11-h11**: When condition b and d are true, delegate to the hotel-selection-based-on-condition-priority skill.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - In this case, the meeting starts at 09:30, so condition a is false.
2. **Check condition b**: Lead guest arrives by train (high-speed or conventional).  
   - The lead guest arrives by high-speed train, so condition b is true.
3. **Check condition d**: Arrival time is at or after 22:00 on the check-in date.  
   - The arrival is at 19:30, so condition d is false.
4. **Check condition c**: Booking covers at least three consecutive nights.  
   - The stay is for one night, so condition c is false.
5. **Default (d)**: If all conditions are false, select the default hotel (Songting Hotel).

## Cautions
- Ensure conditions are evaluated in order (a → b → c → d).
- If condition b is true but d is false, the hotel selection may depend on other factors not specified in the problem.
- The default hotel (Songting Hotel) is used only if all conditions are false.