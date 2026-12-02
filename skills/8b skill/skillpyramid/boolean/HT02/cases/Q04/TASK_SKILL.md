# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic for business trip itineraries.

## Possible Strategies
1. Evaluate conditions in priority order: a (meeting time) → b (arrival method) → c (stay duration)
2. Map the first true condition to the corresponding hotel option
3. Use default logic if all conditions a-c are false

## Retrieved Lessons
- Condition a (meeting before 09:00) maps to Hechuan Hotel
- Condition b (train arrival) maps to Hechuan Hotel
- Condition c (three consecutive nights) maps to Hechuan Hotel
- Default logic uses arrival time (d), first visit (e), and group size (f) to select between Songting, Yunbo, or Qinglan Hotels

## Execution Checklist
- Check if meeting starts before 09:00 on check-in day after (condition a). If true, select Hechuan Hotel.
- If condition a is false, check if lead guest arrived by train (condition b). If true, select Hechuan Hotel.
- If conditions a and b are false, check if stay covers three consecutive nights (condition c). If true, select Hechuan Hotel.
- If all a-c are false: 
  - If arrival time ≥22:00, select Songting Hotel
  - If first visit (e) is true, select Hechuan Hotel
  - If group size ≥2 (f), select Yunbo Hotel
  - Default: select Qinglan Hotel

## Cautions
- Conditions must be evaluated in strict priority order (a → b → c)
- Arrival time (d) only influences default logic
- Group size (f) only influences default logic
- First visit (e) only influences default logic
- Ensure all six facts are correctly mapped to conditions

Current observations and environment feedback always override this skill.