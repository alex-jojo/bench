# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic.

## Possible Strategies
1. Evaluate conditions in priority order: a → b → c
2. If condition a is true (meeting before 09:00 on check-in day after), select **Hechuan Hotel**
3. If condition b is true (train arrival), select **Hechuan Hotel**
4. If condition c is true (three consecutive nights), select **Hechuan Hotel**
5. If all conditions a, b, c are false:
   - Check arrival time (d): if ≥22:00, select **Songting Hotel**
   - If first visit (e) is true, select **Hechuan Hotel**
   - If group size ≥2 (f), select **Yunbo Hotel**
   - Default: select **Qinglan Hotel**

## Retrieved Lessons
- **condition-to-hotel-mapper**: Maps conditions to hotels using priority-based evaluation with strict order (a → b → c). Arrival time (d) and first visit (e) influence default logic when primary conditions fail.

## Execution Checklist
- **Check condition a**: Is the meeting before 09:00 on the day after check-in? (Answer: No, meeting starts at 09:10)
- **Check condition b**: Is the lead guest's intercity arrival by train? (Answer: No, arrived by car)
- **Check condition c**: Are at least three consecutive nights booked? (Answer: No, only 2 nights)
- **Check condition d**: Is arrival time ≥22:00 on check-in date? (Answer: Yes, arrival at 23:10)
- **Check condition e**: Is this the lead guest's first visit? (Answer: Yes)
- **Check condition f**: Are at least two people on the trip? (Answer: No, lead guest alone)

## Cautions
- Conditions must be evaluated in strict priority order (a → b → c)
- Arrival times must be compared against 22:00 cutoff precisely
- Default logic prioritizes arrival time (d) over first visit (e) status
- Group size (f) only influences default logic when all primary conditions fail

Current observations and environment feedback always override this skill.