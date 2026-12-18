# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a → b → c in sequence. If all are false, use the default option.

## Possible Strategies
1. Check if the first meeting starts before 09:00 (condition a)
2. Verify intercity arrival method (condition b)
3. Confirm stay duration (condition c)
4. If all conditions are false, use the default hotel selection

## Retrieved Lessons
- When condition a (meeting before 09:00) is true, select Songting Hotel (HT-ht11-h05)
- When condition b (train arrival) is true, select Hechuan Hotel (HT-ht11-h20)
- When condition c (three-night stay) is true, select Hechuan Hotel (HT-ht11-h06)
- Default selection applies only when all conditions are false (HT-ht11-h12)

## Execution Checklist
1. **Check meeting time**: First meeting is at 08:45 (before 09:00) → condition a is true
2. **Verify arrival method**: Lead guest arrives via flight → condition b is false
3. **Confirm stay duration**: Trip covers one night → condition c is false
4. **Evaluate conditions**: Since condition a is true and conditions b/c are false, select Songting Hotel
5. **Confirm arrival time**: Arrival at 20:40 (before 22:00) → condition d is false (but irrelevant since a is true)
6. **Check lead guest history**: Has visited before → condition e is false (but irrelevant since a is true)
7. **Check trip size**: Only lead guest → condition f is false (but irrelevant since a is true)

## Cautions
- Strictly follow the a → b → c evaluation order
- Condition a takes priority over other conditions
- Arrival time (condition d) only matters if a/b/c are false
- Ensure accurate timing data for meetings and arrivals

Current observations and environment feedback always override this skill.