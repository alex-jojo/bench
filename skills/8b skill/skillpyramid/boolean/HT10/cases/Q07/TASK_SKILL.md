# Hotel Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a, b, c in order. If all are false, apply default selection logic considering arrival time and trip specifics.

## Possible Strategies
1. Evaluate conditions a (meeting time), b (intercity transport), and c (nights count) in sequence
2. Use the first true condition to determine hotel selection
3. If all a, b, c are false, apply default logic considering arrival time (d) and first visit status (e)

## Retrieved Lessons
- Condition a (meeting before 09:00) is false (meeting at 09:10)
- Condition b (train arrival) is false (arriving by car)
- Condition c (3+ consecutive nights) is false (2 nights)
- Condition d (arrival after 22:00) is true (23:10 arrival)
- Condition e (first visit) is false (has visited before)
- Condition f (multiple people) is false (traveling alone)

## Execution Checklist
1. Verify all a, b, c conditions are false
2. Confirm arrival time (d = true) and first visit status (e = false)
3. Apply default selection logic for when a, b, c are all false
4. Select hotel based on remaining conditions and trip specifics

## Cautions
- Default selection logic must account for arrival time cutoff (d) when all a, b, c are false
- Avoid selecting Hechuan Hotel when b is false and d is true
- Ensure proper evaluation order (a → b → c) before applying defaults
- The lead guest's travel pattern (car arrival, previous visits) influences final selection

Current observations and environment feedback always override this skill.