# Hotel Selection with Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a (early meeting), b (train arrival), and c (multi-night stay) in order. If all are false, use the default option.

## Possible Strategies
1. Check if the meeting starts before 09:00 on the day after check-in (condition a)
2. Verify arrival method (train vs flight) for condition b
3. Confirm stay duration for condition c
4. Apply policy mapping to select hotel based on the first true condition

## Retrieved Lessons
- hotel-selection-for-condition-a: Selects Songting Hotel when condition a is true
- train-arrival-hotel-selection: Selects Hechuan Hotel when condition b is true
- ht-ht11-h15: Prioritizes condition a over other conditions

## Execution Checklist
1. **Check meeting time**: The first meeting is at 08:45 (before 09:00) → condition a is true
2. **Verify arrival method**: Lead guest arrives by flight → condition b is false
3. **Confirm stay duration**: Request covers one night → condition c is false
4. **Apply policy mapping**: Since condition a is the first true condition, select Songting Hotel as per hotel-selection-for-condition-a

## Cautions
- Assumes condition a takes precedence over other conditions
- Requires accurate timing data for meeting and arrival
- If condition a is false, evaluate condition b (train arrival) next
- Default option is only used if all conditions a-c are false

Current observations and environment feedback always override this skill.