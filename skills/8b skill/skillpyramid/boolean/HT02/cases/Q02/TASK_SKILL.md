# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic for business trip itineraries.

## Possible Strategies
1. Check if the first meeting starts strictly before 09:00 on the day after check-in (condition a)
2. Verify if the lead guest arrived by train (condition b)
3. Confirm if the booking covers three consecutive nights (condition c)
4. If all above are false, check arrival time relative to 22:00 cutoff (condition d)
5. Evaluate if this is the lead guest's first visit (condition e)
6. Confirm group size (condition f)

## Retrieved Lessons
- Conditions are evaluated in strict priority order (a → b → c)
- Arrival time (d) only influences default logic
- Group size (f) only influences default logic
- First visit (e) only influences default logic

## Execution Checklist
- Check if meeting starts before 09:00 (condition a): False (starts at 09:00)
- Check if lead guest arrived by train (condition b): False (arrived by coach)
- Check if booking covers three consecutive nights (condition c): True (3 nights booked)
- Select hotel based on first true condition: Hechuan Hotel (condition c)
- If all conditions false: Check arrival time (d): True (arrives at 22:00)
- If first visit (e): True (lead guest's first visit)
- If group size ≥2 (f): True (2 travelers)

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c)
- Transportation type affects condition b evaluation
- Arrival time cutoff is strictly 22:00 local time
- Default logic only applies if all priority conditions (a-c) are false

Current observations and environment feedback always override this skill.