# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on company travel policy conditions and lead guest details, evaluating conditions a, b, c in order and applying default logic when all are false.

## Possible Strategies
1. Evaluate condition a (meeting before 09:00) first
2. Check condition b (train arrival) if a is false
3. Verify condition c (3-night stay) if a and b are false
4. Apply default logic for single traveler first visit (e=true, f=false)

## Retrieved Lessons
- When conditions a, b, c are false, default logic applies
- Default selection considers first visit (e=true) and single traveler status (f=false)
- Hechuan Hotel is not excluded when conditions a-c are false
- Priority rules from condition-a-priority-rules apply only when condition a is true

## Execution Checklist
- Check if meeting starts before 09:00 (condition a): false (meeting at 09:30)
- Verify intercity transport type (condition b): false (flight, not train)
- Confirm stay duration (condition c): false (1 night, not 3+)
- Default selection: apply for first visit (e=true) with single traveler (f=false)
- Select hotel based on default logic (Hechuan Hotel)

## Cautions
- Default selection assumes no specific hotel preference for single travelers
- Arrival time (d) is irrelevant when conditions a-c are false
- Meeting time (a) is critical for priority selection when true
- Ensure no conflicting conditions override default logic

Current observations and environment feedback always override this skill.