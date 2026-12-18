# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a → b → c in sequence and applying the first true condition's hotel selection rule or default.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a)
2. Verify train arrival (condition b) if a is false
3. Confirm three-night stay (condition c) if a and b are false
4. Use default selection if all conditions are false

## Retrieved Lessons
- When condition a (meeting before 09:00) is true, select Songting Hotel
- When condition b (train arrival) is true and conditions a/c are false, select Hechuan Hotel
- When condition c (three consecutive nights) is true and conditions a/b are false, default to Qinglan Hotel
- Condition d (arrival after 22:00) only applies if all prior conditions are false

## Execution Checklist
1. Verify meeting time: 08:30 (condition a = true)
2. Check intercity travel: high-speed train (condition b = true)
3. Confirm stay duration: 3 consecutive nights (condition c = true)
4. Evaluate conditions in order: a → b → c
5. Select Songting Hotel for condition a (first true condition)

## Cautions
- Strictly follow a → b → c evaluation order
- Condition d only applies if all prior conditions are false
- Ensure all six facts are uniquely applied across conditions
- Do not override condition priorities

Current observations and environment feedback always override this skill.