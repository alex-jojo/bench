# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel for a business trip based on conditions a (early meeting), b (train arrival), c (consecutive nights), and a default policy. Conditions are evaluated in order: a → b → c → default.

## Possible Strategies
1. **Check condition a**: If the first meeting is before 09:00, select Qinglan Hotel.
2. **Check condition b**: If the lead guest arrived via train (not flight/car), select Yunbo Hotel.
3. **Check condition c**: If the booking covers three consecutive nights, select Hechuan Hotel.
4. **Default**: If all conditions fail, select Qinglan Hotel.

## Retrieved Lessons
- **condition-order-hotel-mapping**: Conditions are evaluated in fixed order (a → b → c → default). The default policy is Qinglan Hotel when all conditions are false.

## Execution Checklist
- **Verify condition a**: Is the first meeting strictly before 09:00? (Current meeting at 14:00 → **false**)
- **Verify condition b**: Is the lead guest's final intercity leg a train? (Flight followed by metro → **false**)
- **Verify condition c**: Does the booking cover three consecutive nights? (One night → **false**)
- **Apply default**: All conditions false → **Select Qinglan Hotel**

## Cautions
- Conditions must be evaluated strictly in order. Default policy assumes no additional factors beyond a/b/c. If the trip duration or arrival time changes, re-evaluate conditions.