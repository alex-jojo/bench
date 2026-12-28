# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on company travel policy, evaluating conditions a, b, c, d in order. If any condition is true, apply the corresponding hotel selection rule. Otherwise, use the default.

## Possible Strategies
1. Check condition a (meeting time) first. If true, select Hechuan Hotel.
2. If condition a is false, check condition b (train arrival). If true, select Yunbo Hotel.
3. If condition b is false, check condition c (three consecutive nights). If true, select Songting Hotel.
4. If condition c is false, check condition d (arrival after 22:00). If true, select Qinglan Hotel.
5. If none of the conditions are true, use the default (Qinglan Hotel).

## Retrieved Lessons
- **hotel-selection-condition-priority**: Prioritize condition b (train arrival) over other conditions when applicable.
- **HT-ht08-h19**: Select Hechuan Hotel when condition a (meeting before 09:00) and e (first visit) are true.
- **HT-ht08-h20**: Prioritize condition d (arrival after 22:00) when applicable.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in?  
   - Meeting is at 14:00 → **False**.
2. **Check condition b**: Final intercity leg is a train?  
   - High-speed train → **True**. Select **Yunbo Hotel**.
3. If condition b is false, check condition c: Booking covers at least three consecutive nights?  
   - Trip is one night → **False**.
4. If condition c is false, check condition d: Arrival at or after 22:00?  
   - Arrival at 20:40 → **False**.
5. If all conditions are false, use default (Qinglan Hotel).

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d).
- Prioritize train arrival (b) over other conditions when applicable.
- Ensure condition a (meeting time) is evaluated before condition b.
- Current observations and environment feedback always override this skill.