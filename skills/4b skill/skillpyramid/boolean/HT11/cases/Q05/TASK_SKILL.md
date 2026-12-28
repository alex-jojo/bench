# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the lead guest's train arrival and company travel policy conditions.

## Possible Strategies
Evaluate the three conditions in order: a (meeting before 09:00), b (train arrival), and c (three-night stay). If condition b is true, select Hechuan Hotel. If none are true, use the default.

## Retrieved Lessons
- HT-ht11-h08: Select Hechuan Hotel when condition b (train arrival) is true.
- HT-ht11-h06: Select Hechuan Hotel if condition b (train) or c (three nights) is true.
- HT-ht11-h11: Use shared logic for conditions a, c, or b.

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the day after check-in?  
   - **False** (meeting at 14:00, which is after 09:00).
2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - **True** (high-speed train arrival).
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - **False** (trip covers one night).
4. **Apply condition b**: Since condition b is true, select **Hechuan Hotel**.

## Cautions
- Ensure the final intercity leg is indeed a train (not bus, flight, or car).
- Verify that the trip duration meets condition c if applicable.
- The first true condition in the ordered evaluation takes precedence.
- Current observations and environment feedback always override this skill.