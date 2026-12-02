# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions and priority rules.

## Possible Strategies
Evaluate conditions a (meeting before 09:00 on check-in day after), b (train intercity leg), and c (three consecutive nights) in order. If condition c is the first true condition, select Songting Hotel. If all conditions are false, use the default hotel selection.

## Retrieved Lessons
- When condition c (three consecutive nights) is the first true condition in the a → b → c priority sequence, select Songting Hotel.
- Exclude Qinglan Hotel when conditions e (first visit), c (three nights), and d (arrival after 22:00) are true, but this scenario does not apply here.
- Flight intercity leg (b=false) affects selection, so condition b is not met.

## Execution Checklist
1. Check if the first meeting starts before 09:00 on the check-in day after (condition a). If true, select Songting Hotel.
2. If condition a is false, check if the intercity leg is a train (condition b). If true, select Songting Hotel.
3. If both a and b are false, check if the stay covers three consecutive nights (condition c). If true, select Songting Hotel.
4. If all conditions are false, use the default hotel selection (not applicable here).

## Cautions
- Ensure condition evaluation follows a → b → c strictly.
- Flight intercity leg (b=false) means condition b is not met.
- The first meeting starts at 09:30, making condition a false.
- The stay is three consecutive nights, making condition c true.

Current observations and environment feedback always override this skill.