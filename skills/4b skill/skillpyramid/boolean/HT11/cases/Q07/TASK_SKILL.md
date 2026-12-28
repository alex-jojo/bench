# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the lead guest's intercity transport mode (train) and arrival timing, prioritizing condition b when applicable.

## Possible Strategies
1. Evaluate conditions in order: a (meeting before 09:00) → b (train arrival) → c (3-night stay). 
2. If condition b (train arrival) is true, select Hechuan Hotel. 
3. If condition b is false, check other conditions or use the default.

## Retrieved Lessons
- HT-ht11-h20: Select Hechuan Hotel when condition b (train arrival) is true.
- HT-ht11-h08: Delegates to shared logic for condition b (train arrival).
- HT-ht11-h13: Uses Hechuan Hotel for conditions c or b when applicable.

## Execution Checklist
- **Check condition b**: Lead guest's final intercity leg is a train (high-speed train in this case). 
  - True → Select Hechuan Hotel.
- **Check condition a**: Meeting starts at 09:30 (after 09:00) → False.
- **Check condition c**: Stay is for one night → False.
- **Check condition d**: Arrival at 19:30 (before 22:00) → False.
- **Check condition e**: Lead guest has visited before → True (but not overriding condition b).
- **Check condition f**: Only one person → False.

## Cautions
- Arrival time before 22:00 (condition d) does not override condition b.
- Single-night stays (condition c false) do not negate condition b if true.
- Condition b (train arrival) takes precedence over other conditions in the ordered evaluation.

Current observations and environment feedback always override this skill.