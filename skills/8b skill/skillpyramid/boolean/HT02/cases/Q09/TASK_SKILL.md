# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic for business trip itineraries.

## Possible Strategies
1. Evaluate conditions in priority order: a (meeting time) → b (arrival method) → c (stay duration)
2. Map first true condition to hotel selection using established criteria
3. Use default logic if all primary conditions are false

## Retrieved Lessons
- Condition 'c' (three consecutive nights) directly maps to **Hechuan Hotel**
- Arrival by coach (b=false) and first visit status (e=false) influence default logic
- Meeting start time (a=false) does not trigger special selection criteria

## Execution Checklist
- Check if meeting starts before 09:00 (a): **No** (starts at 09:00)
- Verify arrival method (b): **No** (intercity coach, not train)
- Confirm consecutive nights (c): **Yes** (3 nights booked)
- Evaluate arrival time (d): **Irrelevant** (c already triggers selection)
- Check first visit status (e): **No** (lead guest has visited before)
- Confirm group size (f): **Yes** (2 travelers)

## Cautions
- Conditions must be evaluated in strict priority order (a → b → c)
- Consecutive nights (c) take precedence over arrival time (d) in selection logic
- Default logic only applies when all primary conditions are false
- Group size (f) and first visit status (e) only influence default selections

Current observations and environment feedback always override this skill.