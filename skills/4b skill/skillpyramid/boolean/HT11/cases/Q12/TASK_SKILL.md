# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the company's travel policy by evaluating specific conditions in order and applying the first true condition, or the default if all conditions are false.

## Possible Strategies
Evaluate conditions a, b, c, and d in sequence. If none are true, use the default. Each condition and default maps to one of the four hotels.

## Retrieved Lessons
- HT-ht11-h15: Condition a (meeting before 09:00) maps to Hechuan Hotel.
- HT-ht11-h07: Conditions b (train arrival) and d (arrival after 22:00) map to Yunbo Hotel.
- HT-ht11-h10: Condition c (three nights) maps to Hechuan Hotel.
- Default: Not explicitly defined, but determined by the problem's structure.

## Execution Checklist
1. **Check Condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - **False** (meeting at 09:30).
2. **Check Condition b**: Lead guest's final intercity leg is a train.  
   - **False** (flight into city).
3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - **False** (one-night stay).
4. **Check Condition d**: Arrival at or after 22:00 on check-in date.  
   - **False** (arrival at 19:30).
5. **Default**: All conditions are false, so use the default.

## Cautions
- Ensure conditions are evaluated in order (a → b → c → d).
- The default is not explicitly defined but must be one of the four hotels.
- Verify that the lead guest's circumstances match the conditions.