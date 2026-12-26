# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip based on company policy, using conditions a (meeting time), c (nights), and d (arrival time) in order, with lead guest travel mode (b) and visit history (e) as influencing factors.

## Possible Strategies
1. Evaluate condition a (meeting starts before 09:00) first using the shared evaluation skill.
2. If condition a is true, apply hotel selection logic based on a's outcome.
3. If condition a is false, check condition c (3+ consecutive nights) and d (arrival ≥22:00).
4. If c and d are true, select Hechuan Hotel.
5. If conditions b (train arrival) is true, select Hechuan Hotel.
6. If none of the conditions apply, use the default hotel selection.

## Retrieved Lessons
- HT-ht08-h10: Hechuan Hotel is selected when c (3+ nights) and d (arrival ≥22:00) are true after a is false.
- HT-ht08-h16: Qinglan Hotel is selected when a is true, arrival is by train (b), and meeting is before 09:00.
- HT-ht08-h13: Hechuan Hotel is selected when b (train arrival) is true and a is false.
- evaluate-condition-a-check: Meeting time evaluation is critical for condition prioritization.

## Execution Checklist
1. **Evaluate Condition a**: Use the shared `evaluate-condition-a-check` skill to determine if the meeting starts strictly before 09:00 on the morning after check-in.
   - If true, apply hotel selection logic based on a's outcome.
2. **Check Condition c and d**: If a is false, verify:
   - **c**: The booking covers at least three consecutive nights.
   - **d**: Arrival is at or after 22:00 on the check-in date.
   - If both c and d are true, select **Hechuan Hotel**.
3. **Check Condition b**: If a is false, confirm if the lead guest's final intercity leg is a train (b = true).
   - If true, select **Hechuan Hotel**.
4. **Default Selection**: If all conditions are false, select the default hotel (typically Hechuan Hotel, as per retrieved skills).

## Cautions
- **Condition Order Matters**: Always evaluate condition a first, followed by c/d, then b.
- **Arrival Mode Specificity**: Conditions related to train arrivals (b) are only applicable if the lead guest arrives by train.
- **Time Zone Sensitivity**: All time checks must use local time at the destination.
- **Default Handling**: The default hotel selection should only be used when all conditions are explicitly false.

Current observations and environment feedback always override this skill.