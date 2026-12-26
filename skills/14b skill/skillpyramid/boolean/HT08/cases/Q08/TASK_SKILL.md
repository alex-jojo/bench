# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on company travel policy conditions involving arrival time, meeting schedules, and trip details.

## Possible Strategies
Evaluate conditions in priority order: 
1. Check if condition a (meeting before 09:00) is true using shared evaluation logic
2. If a is false, check if condition b (train arrival) is true
3. If both a and b are false, check condition c (three+ nights)
4. Default to remaining hotel if all conditions are false

## Retrieved Lessons
- HT-ht08-h16: Qinglan Hotel is selected when a (meeting before 09:00) and b (train arrival after 22:00) are both true
- HT-ht08-h10: Hechuan Hotel is selected when c (three+ nights) and d (arrival ≥22:00) are true after a is false
- evaluate-condition-a-check: Must prioritize evaluating condition a first using shared logic

## Execution Checklist
1. [reuse skill: evaluate-condition-a-check] to determine if meeting starts before 09:00 on morning after check-in
2. If condition a is true:
   - Confirm arrival method is train (condition b)
   - If both a and b are true, select **Qinglan Hotel**
3. If condition a is false:
   - Check if arrival is by train (condition b)
   - If b is true, select **Hechuan Hotel**
   - If b is false, check if booking covers three+ nights (condition c)
   - If c is true, select **Hechuan Hotel**
   - If all conditions are false, select **Yunbo Hotel** as default

## Cautions
- Must strictly follow condition evaluation order (a > b > c)
- Incorrect hotel selection risks policy violations
- Ensure arrival times are validated using local destination time
- Condition b only applies to train arrivals (not buses, flights, or cars)

Current observations and environment feedback always override this skill.