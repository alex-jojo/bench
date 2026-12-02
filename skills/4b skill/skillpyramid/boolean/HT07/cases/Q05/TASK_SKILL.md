# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions a, b, c, d in order. If none are true, use the default.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the morning after check-in. If true, select Songting Hotel.
2. **Evaluate Condition b**: Check if the final intercity leg is a train. If true, and arrival is after 22:00 (condition d), select Hechuan Hotel.
3. **Evaluate Condition c**: Check if the booking covers at least three consecutive nights. If true, select based on other factors.
4. **Evaluate Condition d**: Check if the hotel arrival is at or after 22:00. If true, select Yunbo Hotel.
5. **Default**: If all conditions are false, select the default hotel based on remaining factors.

## Retrieved Lessons
- **HT-ht07-h15**: If condition d (arrival after 22:00) is true, select Yunbo Hotel.
- **HT-ht07-h14**: If condition b (train) and d (arrival after 22:00) are true, select Hechuan Hotel.
- **HT-ht07-h13**: If condition a (meeting before 09:00) is true, select Songting Hotel.
- **HT-ht07-h02**: If condition a is true, select Songting Hotel.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00? (False in this case)
2. **Check Condition b**: Final intercity leg is a train? (False, flight is used)
3. **Check Condition c**: Booking covers three nights? (False, only one night)
4. **Check Condition d**: Arrival after 22:00? (False, arrival at 20:40)
5. **Default**: All conditions false → Select default hotel.

## Cautions
- Ensure all conditions are evaluated in order. Default selection requires no specific condition met.
- The default hotel is not explicitly defined in the problem but must be chosen from the available options.
- Verify that all six facts (a-f) are uniquely applied across conditions and the default.