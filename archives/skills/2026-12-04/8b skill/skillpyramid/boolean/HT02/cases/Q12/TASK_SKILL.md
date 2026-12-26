# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on evaluated conditions (a → b → c) and default logic for business trip itineraries.

## Possible Strategies
1. Check if the first meeting starts before 09:00 on the check-in day after (condition a)
2. Verify if the lead guest arrived by train (condition b)
3. Confirm if the booking covers three consecutive nights (condition c)
4. Use default logic for arrival time (d), first visit (e), or group size (f) if all primary conditions are false

## Retrieved Lessons
- Condition a (early meeting) takes priority over other conditions
- Train arrival (condition b) selects Hechuan Hotel when evaluated
- Consecutive night count (condition c) also selects Hechuan Hotel
- Default logic prioritizes arrival time (≥22:00 → Songting Hotel), first visit (e → Hechuan Hotel), and group size (≥2 → Yunbo Hotel)

## Execution Checklist
- Check meeting time relative to check-in date (08:20 satisfies condition a)
- Confirm arrival method (train satisfies condition b)
- Verify stay duration (5 nights satisfies condition c)
- If all primary conditions fail: 
  - Check arrival time (23:10 ≥22:00 → Songting Hotel)
  - Confirm first visit status (e = true → Hechuan Hotel)
  - Check group size (f = false → default Qinglan Hotel)

## Cautions
- Conditions are evaluated in strict priority order (a → b → c)
- Arrival time only affects default logic when primary conditions fail
- Group size and first visit status only influence default selection
- Ensure accurate timing information for conditions a and d

Current observations and environment feedback always override this skill.