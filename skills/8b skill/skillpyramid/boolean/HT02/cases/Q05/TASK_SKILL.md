# Hotel Selection by Condition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic for business trip itineraries.

## Possible Strategies
1. Check if the first meeting after check-in starts before 09:00 (condition a)
2. Verify if the lead guest arrived via train (condition b)
3. Confirm if the stay includes three consecutive nights (condition c)
4. If all above are false, use arrival time (d), first visit status (e), and group size (f) for default selection

## Retrieved Lessons
- Condition a (meeting before 09:00) directly maps to Hechuan Hotel
- Train arrival (condition b) also maps to Hechuan Hotel
- Three-night stay (condition c) maps to Hechuan Hotel
- Arrival after 22:00 (d) maps to Songting Hotel
- First visit (e) defaults to Hechuan Hotel
- Group size ≥2 (f) defaults to Yunbo Hotel

## Execution Checklist
- Check meeting time relative to check-in date (08:30 → condition a true)
- Confirm intercity arrival method (high-speed train → condition b true)
- Verify consecutive nights (3 nights → condition c true)
- Since condition a is true, select Hechuan Hotel immediately
- No need to evaluate lower-priority conditions

## Cautions
- Conditions must be evaluated in strict order (a → b → c)
- Time thresholds are strict (08:59 is valid, 09:00 is not)
- Ensure no conflicting conditions apply simultaneously
- Default logic only activates if all primary conditions are false

Current observations and environment feedback always override this skill.