# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the priority evaluation of conditions a (early meeting), b (train arrival), and c (three-night stay).

## Possible Strategies
1. Check if condition a (meeting before 09:00) is true. If yes, select Songting Hotel.
2. If condition a is false, check condition b (train intercity leg). If true, select Songting Hotel.
3. If both a and b are false, check condition c (three consecutive nights). If true, select Songting Hotel.
4. If all conditions are false, use the default hotel selection (excluding Qinglan Hotel).

## Retrieved Lessons
- **HT-ht12-h20**: Select Songting Hotel when condition a is true (meeting before 09:00).
- **HT-ht12-h15**: Select Songting Hotel when condition b (train arrival) is the first true condition.
- **HT-ht12-h19**: Select Songting Hotel when condition c (three-night stay) is the first true condition.

## Execution Checklist
1. **Check condition a**: Verify if the first meeting after check-in starts before 09:00.  
   - In this case, the meeting starts at 08:30, so **condition a is true**.
2. **Evaluate priority**: Since condition a is true, prioritize it over conditions b and c.  
   - Even though the intercity leg is a train (condition b), condition a takes precedence.
3. **Select hotel**: Based on condition a being true, select **Songting Hotel**.

## Cautions
- Ensure strict adherence to the condition priority order (a → b → c).
- Confirm timing data accuracy for condition a (e.g., 08:30 is valid for condition a).
- Exclude Qinglan Hotel unless conditions e, c, and d are all true, which is not the case here.

Current observations and environment feedback always override this skill.