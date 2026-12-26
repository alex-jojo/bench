# Hotel Selection by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the priority evaluation of conditions a (meeting time), b (intercity transport type), and c (consecutive nights) in that order. 

## Possible Strategies
1. Check if the meeting starts strictly before 09:00 on the day after check-in (condition a)
2. Verify if the lead guest arrived via train (condition b)
3. Confirm three consecutive nights booking (condition c)
4. If all conditions are false, use the default hotel selection

## Retrieved Lessons
- When condition c (three consecutive nights) is the first true condition in the a → b → c sequence, select Songting Hotel
- Exclude Songting Hotel when condition a is true
- Train intercity leg (condition b) takes priority over condition c
- Arrival time comparisons must use 22:00 cutoff

## Execution Checklist
- Check if meeting starts before 09:00 (condition a): False (starts at 09:00)
- Verify intercity transport type (condition b): False (arrived by coach)
- Confirm three consecutive nights (condition c): True
- Since condition c is the first true condition in the priority sequence, select Songting Hotel

## Cautions
- Ensure arrival time comparisons use 22:00 cutoff
- Verify intercity transport type accurately
- Confirm consecutive nights count
- Songting Hotel is selected when condition c is the first true condition

Current observations and environment feedback always override this skill.