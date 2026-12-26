# Hotel Selection by Condition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic for business trip itineraries.

## Possible Strategies
1. Check if the first meeting starts before 09:00 on the day after check-in (condition a)
2. Verify if the lead guest arrived via train (condition b)
3. Confirm if the booking covers three consecutive nights (condition c)
4. If all above fail, check arrival time relative to 22:00 cutoff (condition d)
5. Evaluate if this is the lead guest's first visit (condition e)
6. Check group size (condition f)

## Retrieved Lessons
- When condition b (train arrival) is true, select **Hechuan Hotel** regardless of other factors
- Conditions are evaluated in strict priority order (a → b → c)
- Arrival time (d) only influences default logic when all primary conditions fail

## Execution Checklist
- Check if meeting starts before 09:00 (a): false (09:30)
- Check if lead guest arrived via train (b): true (high-speed train)
- Check for three consecutive nights (c): false (one night)
- Since condition b is true, select **Hechuan Hotel**

## Cautions
- Prioritize condition b over other factors when train arrival is confirmed
- Ensure strict adherence to evaluation order (a → b → c)
- Verify arrival time calculations against 22:00 cutoff when needed

Current observations and environment feedback always override this skill.